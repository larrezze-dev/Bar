"""Build a neutral test model (*.model.json) in RSTAB via the official API, calculate it and
store RSTAB's results as golden reference data.

Run with RSTAB's bundled Python (has dlubal.api); RSTAB must be running:

    "C:\\Program Files\\Dlubal\\RSTAB 9.16\\bin\\python.exe" tests/oracle/rstab_builder.py \
        tests/oracle/cases/portal_frame_01.model.json [--dry-run] [--keep-model]

--dry-run  only builds the protobuf messages (validates field names/enums) - no connection.

API quota: the Dlubal Free plan limits monthly *Core* calls, so the builder creates every object
in ONE create_object_list call and fetches each result type once. Golden data is committed so
tests normally run without RSTAB.
API key: read by dlubal.api from %LOCALAPPDATA%\\Dlubal\\api\\config.ini (default key). Never
printed or stored in the repo.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from dlubal.api import rstab

sc, ld, lo, tn, tm = (rstab.structure_core, rstab.loading, rstab.loads,
                      rstab.types_for_nodes, rstab.types_for_members)

GOLDEN = Path(__file__).resolve().parent / "golden"

MEMBER_TYPES = {
    "beam": "TYPE_BEAM", "truss": "TYPE_TRUSS", "truss_only_n": "TYPE_TRUSS_ONLY_N",
    "tension": "TYPE_TENSION", "compression": "TYPE_COMPRESSION", "buckling": "TYPE_BUCKLING",
    "cable": "TYPE_CABLE", "rigid": "TYPE_RIGID", "spring": "TYPE_SPRING",
    "definable_stiffness": "TYPE_DEFINABLE_STIFFNESS",
    "coupling_rigid_rigid": "TYPE_COUPLING_RIGID_RIGID", "coupling_rigid_hinge": "TYPE_COUPLING_RIGID_HINGE",
    "coupling_hinge_rigid": "TYPE_COUPLING_HINGE_RIGID", "coupling_hinge_hinge": "TYPE_COUPLING_HINGE_HINGE",
}
STATIC_TYPES = {
    "linear": "ANALYSIS_TYPE_GEOMETRICALLY_LINEAR",
    "second_order": "ANALYSIS_TYPE_SECOND_ORDER_P_DELTA",
    "large_deformation": "ANALYSIS_TYPE_LARGE_DEFORMATIONS",
}
DISTRIBUTIONS = {
    "uniform": "LOAD_DISTRIBUTION_UNIFORM",
    "concentrated": "LOAD_DISTRIBUTION_CONCENTRATED_1",
    "trapezoidal": "LOAD_DISTRIBUTION_TRAPEZOIDAL",
}
DIRECTIONS = {
    "local_x": "LOAD_DIRECTION_LOCAL_X", "local_y": "LOAD_DIRECTION_LOCAL_Y", "local_z": "LOAD_DIRECTION_LOCAL_Z",
    "global_x": "LOAD_DIRECTION_GLOBAL_X_OR_USER_DEFINED_U_TRUE_LENGTH",
    "global_y": "LOAD_DIRECTION_GLOBAL_Y_OR_USER_DEFINED_V_TRUE_LENGTH",
    "global_z": "LOAD_DIRECTION_GLOBAL_Z_OR_USER_DEFINED_W_TRUE_LENGTH",
    "global_x_projected": "LOAD_DIRECTION_GLOBAL_X_OR_USER_DEFINED_U_PROJECTED_LENGTH",
    "global_y_projected": "LOAD_DIRECTION_GLOBAL_Y_OR_USER_DEFINED_V_PROJECTED_LENGTH",
    "global_z_projected": "LOAD_DIRECTION_GLOBAL_Z_OR_USER_DEFINED_W_PROJECTED_LENGTH",
}
RESULT_TYPES = [
    "STATIC_ANALYSIS_NODES_GLOBAL_DEFORMATIONS",
    "STATIC_ANALYSIS_NODES_SUPPORT_FORCES",
    "STATIC_ANALYSIS_MEMBERS_INTERNAL_FORCES",
    "STATIC_ANALYSIS_MEMBERS_GLOBAL_DEFORMATIONS",
]


def stiff(v) -> float:
    """'inf' -> math.inf (rigid), numbers as given (SI)."""
    return math.inf if v == "inf" else float(v)


def enum(msg_cls, value_name: str) -> int:
    """Resolve an enum value name declared inside a message class (raises if unknown)."""
    return getattr(msg_cls, value_name)


def build_objects(m: dict) -> list:
    objs: list = []
    for mat in m["materials"]:
        objs.append(sc.Material(no=mat["no"], name=mat["name"]))
    for s in m["sections"]:
        objs.append(sc.CrossSection(no=s["no"], name=s["name"], material=s["material"]))
    for n in m["nodes"]:
        x, y, z = n["xyz"]
        objs.append(sc.Node(no=n["no"], coordinate_1=x, coordinate_2=y, coordinate_3=z))
    for h in m.get("member_hinges", []):
        objs.append(tm.MemberHinge(
            no=h["no"], axial_release_n=stiff(h["n"]), axial_release_vy=stiff(h["vy"]),
            axial_release_vz=stiff(h["vz"]), moment_release_mt=stiff(h["mt"]),
            moment_release_my=stiff(h["my"]), moment_release_mz=stiff(h["mz"])))
    for mb in m["members"]:
        kw = dict(no=mb["no"], type=enum(sc.Member, MEMBER_TYPES[mb["type"]]),
                  node_start=mb["nodes"][0], node_end=mb["nodes"][1],
                  cross_section_start=mb["section"],
                  rotation_specification_type=enum(sc.Member, "ROTATION_SPECIFICATION_TYPE_BY_ANGLE"),
                  rotation_angle=math.radians(mb.get("rotation_deg", 0.0)))
        if mb.get("section_end"):
            kw["cross_section_end"] = mb["section_end"]
        if mb.get("hinge_start"):
            kw["member_hinge_start"] = mb["hinge_start"]
        if mb.get("hinge_end"):
            kw["member_hinge_end"] = mb["hinge_end"]
        objs.append(sc.Member(**kw))
    for s in m["nodal_supports"]:
        t, r = s["translation"], s["rotation"]
        objs.append(tn.NodalSupport(
            no=s["no"], nodes=s["nodes"],
            spring_x=stiff(t[0]), spring_y=stiff(t[1]), spring_z=stiff(t[2]),
            rotational_restraint_x=stiff(r[0]), rotational_restraint_y=stiff(r[1]),
            rotational_restraint_z=stiff(r[2])))
    sa = m.get("static_analysis", {"type": "linear"})
    objs.append(ld.StaticAnalysisSettings(
        no=1, analysis_type=enum(ld.StaticAnalysisSettings, STATIC_TYPES[sa["type"]])))
    for lc in m["load_cases"]:
        objs.append(ld.LoadCase(
            no=lc["no"], name=lc["name"], static_analysis_settings=1,
            analysis_type=enum(ld.LoadCase, "ANALYSIS_TYPE_STATIC_ANALYSIS"),
            self_weight_active=bool(lc.get("self_weight", False))))
        for i, nl in enumerate(lc.get("nodal_loads", []), start=1):
            f, mo = nl.get("force", [0, 0, 0]), nl.get("moment", [0, 0, 0])
            objs.append(lo.NodalLoad(
                no=i, load_case=lc["no"], nodes=nl["nodes"],
                load_type=enum(lo.NodalLoad, "LOAD_TYPE_COMPONENTS"),
                components_force_x=f[0], components_force_y=f[1], components_force_z=f[2],
                components_moment_x=mo[0], components_moment_y=mo[1], components_moment_z=mo[2]))
        for i, ml in enumerate(lc.get("member_loads", []), start=1):
            kw = dict(no=i, load_case=lc["no"], members=ml["members"],
                      load_type=enum(lo.MemberLoad, "LOAD_TYPE_" + ml["kind"].upper()),
                      load_distribution=enum(lo.MemberLoad, DISTRIBUTIONS[ml["distribution"]]),
                      load_direction=enum(lo.MemberLoad, DIRECTIONS[ml["direction"]]))
            if ml["distribution"] == "trapezoidal":
                kw.update(magnitude_1=ml["magnitude_1"], magnitude_2=ml["magnitude_2"],
                          distance_a_absolute=ml.get("a", 0.0), distance_b_absolute=ml.get("b", 0.0))
            else:
                kw["magnitude"] = ml["magnitude"]
                if ml["distribution"] == "concentrated":
                    kw["distance_a_absolute"] = ml["a"]
            objs.append(lo.MemberLoad(**kw))
    for co in m.get("load_combinations", []):
        rows = [ld.LoadCombination.ItemsRow(no=i, load_case=lc_no, factor=fac)
                for i, (lc_no, fac) in enumerate(co["items"], start=1)]
        objs.append(ld.LoadCombination(
            no=co["no"], name=co["name"], user_defined_name_enabled=True,
            analysis_type=enum(ld.LoadCombination, "ANALYSIS_TYPE_STATIC_ANALYSIS"),
            static_analysis_settings=1, items=ld.LoadCombination.ItemsTable(rows=rows)))
    return objs


def fetch_results(app, out_dir: Path, model_id) -> None:
    """Store each raw result table as CSV (normalisation to *.results.json: compare.py, P2-09)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in RESULT_TYPES:
        table = app.get_results(results_type=getattr(rstab.results, name), model_id=model_id)
        df = getattr(table, "data", table)
        target = out_dir / f"rstab_{name.lower()}.csv"
        if hasattr(df, "to_csv"):
            df.to_csv(target, index=False)
        else:
            target.write_text(str(df), encoding="utf-8")
        print(f"  wrote {target.relative_to(GOLDEN.parent)}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("model", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--keep-model", action="store_true", help="leave the model open in RSTAB")
    args = ap.parse_args()

    model = json.loads(args.model.read_text(encoding="utf-8"))
    assert model.get("format") == "bar-testmodel" and model.get("version") == 1, "unsupported format"
    objs = build_objects(model)
    print(f"{model['name']}: {len(objs)} API objects built")
    if args.dry_run:
        return 0

    with rstab.Application() as app:
        # Always a fresh model, addressed by explicit model_id: never touch the user's models.
        model_id = app.create_model(name=f"bar_oracle_{model['name']}")
        try:
            app.create_object_list(objs, model_id=model_id)
            app.calculate_all(skip_warnings=True, model_id=model_id)
            fetch_results(app, GOLDEN / model["name"], model_id)
            if warnings := app.get_warnings():
                print("RSTAB warnings:", warnings)
        finally:
            if not args.keep_model:
                app.close_model(save_changes=False, model_id=model_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
