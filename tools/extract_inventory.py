"""extract_inventory.py — build Bar's feature inventory from the RSTAB 9 gRPC API schema.

Usage:
    python tools/extract_inventory.py "C:/Program Files/Dlubal/RSTAB 9.16/tools/WebServiceGrpc/proto/dlubal/api/rstab"
           [--out docs/inventory] [--tasklist TASKLIST.md]

Writes docs/inventory/objects.md and docs/inventory/objects_summary.md.

Clean-room notes (docs/RE_POLICY.md): the schema is only *read*. The output contains object, field
and option identifiers (needed to know which features/options exist) plus descriptions written by
us. Proto comments are discarded by the tokenizer and never reproduced; proto files are not copied.

Dependency-free: Python 3.10+ standard library only. Contains a minimal proto3 parser for the
subset of the language used by the schema (messages, nested messages, enums, oneof, map, services).
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

_TOKEN_RE = re.compile(
    r"""
    (?P<ws>\s+)
  | (?P<lcomment>//[^\n]*)
  | (?P<bcomment>/\*.*?\*/)
  | (?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')
  | (?P<number>-?\d+(?:\.\d+)?)
  | (?P<ident>[A-Za-z_][A-Za-z0-9_.]*)
  | (?P<punct>[{}()\[\];=<>,:])
    """,
    re.VERBOSE | re.DOTALL,
)


@dataclass
class Field:
    name: str
    type: str
    number: int
    repeated: bool = False
    oneof: str | None = None
    refs: list[str] = field(default_factory=list)  # referenced ObjectType ids from field options


@dataclass
class Enum:
    name: str
    values: list[tuple[str, int]] = field(default_factory=list)


@dataclass
class Message:
    name: str
    fields: list[Field] = field(default_factory=list)
    messages: list["Message"] = field(default_factory=list)
    enums: list[Enum] = field(default_factory=list)


@dataclass
class Rpc:
    name: str
    request: str
    response: str


@dataclass
class ProtoFile:
    path: Path
    package: str = ""
    imports: list[str] = field(default_factory=list)
    messages: list[Message] = field(default_factory=list)
    enums: list[Enum] = field(default_factory=list)
    services: dict[str, list[Rpc]] = field(default_factory=dict)


def tokenize(text: str) -> list[str]:
    out: list[str] = []
    pos = 0
    while pos < len(text):
        m = _TOKEN_RE.match(text, pos)
        if not m:
            raise SyntaxError(f"unexpected character {text[pos]!r} at offset {pos}")
        pos = m.end()
        kind = m.lastgroup
        if kind in ("ws", "lcomment", "bcomment"):
            continue
        out.append(m.group())
    return out


class _Parser:
    def __init__(self, tokens: list[str], path: Path):
        self.t = tokens
        self.i = 0
        self.path = path

    # -- helpers ---------------------------------------------------------
    def peek(self, k: int = 0) -> str | None:
        j = self.i + k
        return self.t[j] if j < len(self.t) else None

    def next(self) -> str:
        tok = self.t[self.i]
        self.i += 1
        return tok

    def expect(self, tok: str) -> None:
        got = self.next()
        if got != tok:
            raise SyntaxError(f"{self.path}: expected {tok!r}, got {got!r} (token {self.i})")

    def skip_statement(self) -> None:
        """Skip to the end of a `;`-terminated statement, or a balanced `{}` block."""
        depth = 0
        while self.i < len(self.t):
            tok = self.next()
            if tok == "{":
                depth += 1
            elif tok == "}":
                depth -= 1
                if depth <= 0:
                    return
            elif tok == ";" and depth == 0:
                return

    def skip_brackets(self) -> list[str]:
        """Skip a `[...]` option list; return any `object_type: X` values found inside."""
        refs: list[str] = []
        if self.peek() == "[":
            depth = 0
            while True:
                tok = self.next()
                if tok == "[":
                    depth += 1
                elif tok == "]":
                    depth -= 1
                    if depth == 0:
                        return refs
                elif tok == "object_type" and self.peek() == ":":
                    self.next()
                    refs.append(self.next())
        return refs

    # -- grammar ---------------------------------------------------------
    def parse_file(self) -> ProtoFile:
        pf = ProtoFile(self.path)
        while self.peek() is not None:
            tok = self.peek()
            if tok == "package":
                self.next()
                pf.package = self.next()
                self.expect(";")
            elif tok == "import":
                self.next()
                if self.peek() in ("public", "weak"):
                    self.next()
                pf.imports.append(self.next().strip("\"'"))
                self.expect(";")
            elif tok == "message":
                pf.messages.append(self.parse_message())
            elif tok == "enum":
                pf.enums.append(self.parse_enum())
            elif tok == "service":
                self.next()
                name = self.next()
                pf.services[name] = self.parse_service()
            elif tok == ";":
                self.next()
            else:  # syntax, option, extend, ...
                self.skip_statement()
        return pf

    def parse_message(self) -> Message:
        self.expect("message")
        msg = Message(self.next())
        self.expect("{")
        self._parse_body(msg, oneof=None)
        return msg

    def _parse_body(self, msg: Message, oneof: str | None) -> None:
        while True:
            tok = self.peek()
            if tok == "}":
                self.next()
                return
            if tok == "message":
                msg.messages.append(self.parse_message())
            elif tok == "enum":
                msg.enums.append(self.parse_enum())
            elif tok == "oneof":
                self.next()
                name = self.next()
                self.expect("{")
                self._parse_body(msg, oneof=name)
            elif tok in ("option", "reserved", "extensions", "extend"):
                self.skip_statement()
            elif tok == ";":
                self.next()
            else:
                msg.fields.append(self.parse_field(oneof))

    def parse_field(self, oneof: str | None) -> Field:
        repeated = False
        tok = self.next()
        if tok in ("optional", "required"):
            tok = self.next()
        elif tok == "repeated":
            repeated = True
            tok = self.next()
        if tok == "map":
            self.expect("<")
            k = self.next()
            self.expect(",")
            v = self.next()
            self.expect(">")
            ftype = f"map<{k},{v}>"
        else:
            ftype = tok
        name = self.next()
        self.expect("=")
        number = int(self.next())
        refs = self.skip_brackets()
        self.expect(";")
        return Field(name, ftype, number, repeated, oneof, refs)

    def parse_enum(self) -> Enum:
        self.expect("enum")
        en = Enum(self.next())
        self.expect("{")
        while True:
            tok = self.peek()
            if tok == "}":
                self.next()
                return en
            if tok in ("option", "reserved"):
                self.skip_statement()
                continue
            if tok == ";":
                self.next()
                continue
            name = self.next()
            self.expect("=")
            value = int(self.next())
            self.skip_brackets()
            self.expect(";")
            en.values.append((name, value))

    def parse_service(self) -> list[Rpc]:
        rpcs: list[Rpc] = []
        self.expect("{")
        while True:
            tok = self.peek()
            if tok == "}":
                self.next()
                return rpcs
            if tok != "rpc":
                self.skip_statement()
                continue
            self.next()
            name = self.next()
            self.expect("(")
            if self.peek() == "stream":
                self.next()
            req = self.next()
            self.expect(")")
            self.expect("returns")
            self.expect("(")
            if self.peek() == "stream":
                self.next()
            resp = self.next()
            self.expect(")")
            if self.peek() == "{":
                self.skip_statement()
            else:
                self.expect(";")
            rpcs.append(Rpc(name, req, resp))


def parse_proto(path: Path) -> ProtoFile:
    text = path.read_text(encoding="utf-8", errors="replace")
    return _Parser(tokenize(text), path).parse_file()


# =============================================================================
# Inventory knowledge (written by us, in our own words)
# =============================================================================

# Folder (group) order and one-line description of each group.
GROUPS: list[tuple[str, str]] = [
    ("(root)", "Model-wide definitions: base data, object type registry, add-on list, design/exclusion tables"),
    ("structure_core", "Primary structural objects: nodes, members, member sets, materials, cross-sections"),
    ("types_for_nodes", "Property types assigned to nodes (supports, links)"),
    ("types_for_members", "Property types assigned to members (hinges, eccentricities, springs, design aids)"),
    ("types_for_special_objects", "Property types for special objects (nodal release types)"),
    ("structure_advanced", "Advanced modelling objects (blocks, releases, pulleys, link generators, modifications)"),
    ("base_data_objects", "Model environment objects (terrain)"),
    ("guide_objects", "Construction/visual aids: grids, guidelines, layers, notes, clipping, snapping"),
    ("loading", "Load cases, actions, combinations and per-analysis settings"),
    ("loads", "Concrete load objects applied in a load case"),
    ("load_wizards", "Generators that create loads automatically (snow, wind, area loads, moving loads)"),
    ("imperfections", "Imperfection cases and member/member-set imperfections"),
    ("dynamic_loads", "Input functions for dynamic analyses (spectra, accelerograms, time diagrams)"),
    ("calculation_diagrams", "User-defined result diagrams (load-deformation, convergence, pushover curves)"),
    ("global_parameters", "Named parameters/formulas usable in inputs"),
    ("steel_design", "Steel design (EN 1993, AISC, ...) member-level design objects"),
    ("steel_design_objects", "Steel design configurations per limit state"),
    ("concrete_design_objects", "Concrete design configurations and effective lengths"),
    ("reinforcement", "Reinforcement definitions and durability/exposure for concrete members"),
    ("timber_design", "Timber design member-level objects (service class, moisture, screws ...)"),
    ("timber_design_objects", "Timber design configurations per limit state"),
    ("aluminum_design", "Aluminum design member-level design objects"),
    ("aluminum_design_objects", "Aluminum design configurations per limit state"),
    ("concrete_foundations", "Concrete foundations add-on: isolated footings"),
    ("foundation_design_objects", "Foundation design configurations (concrete, geotechnical, seismic)"),
    ("geotechnical_analysis", "Soil description (boreholes, layers)"),
    ("craneway_design", "Craneway girder design objects"),
    ("digital_twins", "Sensors and measured values compared against computed results"),
    ("wind_simulation", "CFD wind-tunnel simulation global settings"),
    ("types_for_wind_simulation", "Per-object properties for the CFD wind simulation"),
    ("ifc_objects", "Imported IFC models/objects used as background or conversion source"),
    ("layout_and_drawing", "Drawing sheets / layouts"),
    ("print_pictures", "Settings for pictures placed in the printout report"),
    ("graphic_export", "Graphic export (print graphics to image file) options"),
    ("manipulation", "Geometric manipulation enums (move/rotate/mirror)"),
    ("conversion_tables", "Name conversion tables for materials and cross-sections (data exchange)"),
    ("results", "Result query types, result tables and result display settings"),
]

# Per proto file (path without .proto, relative to the rstab/ folder):
#   (purpose in our own words, Bar task IDs)
# Task IDs prefixed with "NEW:" are proposals (see NEW_TASKS) that do not exist in TASKLIST yet.
META: dict[str, tuple[str, str]] = {
    # ---- root ----
    "all": ("Aggregator that imports every object message (no own content)", "—"),
    "application": ("Application service: model handling, object CRUD, calculation, results, export", "P10-05"),
    "base_data": ("Model base data: model type (1D/2D/3D), standards per add-on, axes orientation, add-on activation, general calc options", "P1-04, P11-06"),
    "design_addons": ("List of design add-ons addressable through the API (incl. stress analysis)", "P1-04, P9-12"),
    "modeldataattributes": ("Generic per-model attribute record (number, comment, export ids)", "P1-02"),
    "object_id": ("Typed object identifier (type + number) and lists of them", "P1-02"),
    "object_type": ("Registry of all object types addressable through the API", "P1-02"),
    "objects_to_design": ("Per add-on table of which objects are designed / removed / invalid", "P9-13"),
    "objects_to_exclude": ("Per load case/combination exclusion of objects from the solution", "P6-08"),
    "referenced_object": ("Field annotation describing which object type a field references", "P1-02"),
    # ---- structure_core ----
    "structure_core/node": ("Node with definition type (standard, on member, between nodes/points) and coordinate system (cartesian, polar, cylindrical)", "P1-05"),
    "structure_core/member": ("Member: type, nodes, section distribution (uniform/tapered/curved), rotation, hinges, eccentricities, design properties, reinforcement, tendons", "P1-06, P2-01, P2-08, P2-11, P2-12"),
    "structure_core/member_set": ("Member set (continuous or group) with set-level design properties and concrete reinforcement", "P1-06, P5-06"),
    "structure_core/member_representative": ("Representative member: one design definition shared by several identical members", "P11-04"),
    "structure_core/member_set_representative": ("Representative member set: shared design definition for identical member sets", "P11-04"),
    "structure_core/material": ("Material with type, material model, stress-strain diagram, temperature/time dependency, cost & CO2 data", "P1-07, P4-05, P7-11"),
    "structure_core/cross_section": ("Cross-section: standardized/parametric/built-up/general types, ~180 parametrizations, properties, cost & emissions", "P1-07, P4-01, P4-02, P4-03, P4-04, P7-11"),
    # ---- types_for_nodes ----
    "types_for_nodes/nodal_support": ("Nodal support: springs/restraints per DOF with nonlinearities (failure, friction, diagram, partial activity)", "P1-08, P6-04"),
    "types_for_nodes/nodal_link": ("Nodal link: automatically couples nodes to nearby members/objects within a search space", "P1-16"),
    # ---- types_for_members ----
    "types_for_members/member_hinge": ("Member end hinge: releases/springs per DOF with nonlinear behaviour (diagrams, friction, plastic)", "P1-08, P2-02, P6-04"),
    "types_for_members/member_eccentricity": ("Member end eccentricity: offsets absolute or via section alignment, axial/transverse", "P1-08, P2-02"),
    "types_for_members/member_support": ("Continuous elastic support along a member (translation, shear, rotation; nonlinear)", "P1-08"),
    "types_for_members/member_nonlinearity": ("Member nonlinearity: failure/yielding under tension or compression, slippage", "P6-03"),
    "types_for_members/member_spring": ("Spring member properties: axial stiffness, mass/self-weight, partial activity", "P2-08"),
    "types_for_members/member_definable_stiffness": ("Member with directly entered stiffness values instead of a section", "P2-08"),
    "types_for_members/member_stiffness_modification": ("Stiffness factors per member (partial/total, per design-standard presets)", "P6-08"),
    "types_for_members/member_result_intermediate_point": ("Extra result output points along members", "P7-05"),
    "types_for_members/member_rotational_restraint": ("Rotational restraint from sheeting/purlins for lateral-torsional buckling (continuous/discrete)", "P9-15"),
    "types_for_members/member_shear_panel": ("Shear panel stiffness from trapezoidal sheeting and/or bracing for LTB", "P9-15"),
    "types_for_members/member_transverse_stiffener": ("Transverse stiffeners / end plates / warping restraints along a member (design & warping)", "P9-15, P6-07"),
    "types_for_members/diagonal_brace": ("Purlins with diagonal braces providing lateral restraint for member design", "P9-15"),
    "types_for_members/design_support": ("Design support (bearing) along members for local checks; timber screw reinforcement", "P9-15"),
    "types_for_members/member_connection": ("Member connection (bolted angle-to-angle) with automatic eccentricity", "P9-16"),
    # ---- special objects ----
    "types_for_special_objects/nodal_release_type": ("Nodal release type: releases at a node between connected objects, with nonlinearities", "P1-08, P6-04"),
    # ---- structure_advanced ----
    "structure_advanced/block": ("Block: parametric group of objects inserted with position/rotation and parameters", "P11-01"),
    "structure_advanced/nodal_release": ("Nodal release: assigns a release type to a node and the released members", "P1-08"),
    "structure_advanced/pulley": ("Pulley at nodes for cables (wheel diameter, losses, friction)", "P6-05"),
    "structure_advanced/rule_based_link_generator": ("Rule-based generator of links between columns/beams/walls/slabs/nodes", "P1-16"),
    "structure_advanced/structure_modification": ("Structure modification per LC/CO: stiffness factors and deactivation of objects", "P6-08"),
    # ---- base data objects ----
    "base_data_objects/terrain": ("Terrain model (plane, inclined, table, boreholes, IFC)", "P11-05"),
    # ---- guide objects ----
    "guide_objects/building_grid": ("Building grid (cartesian/polar) with labels, dimensions, origin", "P3-10"),
    "guide_objects/clipping_box": ("Clipping box limiting the displayed region", "P3-10"),
    "guide_objects/clipping_plane": ("Clipping plane limiting the displayed region", "P3-10"),
    "guide_objects/coordinate_system": ("User coordinate system (several definition methods)", "P1-05"),
    "guide_objects/dimension": ("Dimension annotation (linear, angular, slope, elevation)", "P3-10"),
    "guide_objects/group_of_object_selections": ("Named group of saved object selections", "P1-15"),
    "guide_objects/guideline": ("Guideline in a work plane (two points, point+angle, polar, parallel)", "P3-10"),
    "guide_objects/layer": ("Layer for organising objects (visibility, locking, colour)", "P3-10"),
    "guide_objects/layer_group": ("Hierarchical group of layers", "P3-10"),
    "guide_objects/note": ("Annotation note attached to point/node/member", "P3-10"),
    "guide_objects/object_snap": ("Object snap settings (nodes, intersections, perpendicular, grids ...)", "P3-05"),
    "guide_objects/point_cloud": ("Point cloud background object", "P11-05"),
    "guide_objects/section": ("Section (cut) through the model for result display", "P7-05"),
    "guide_objects/tag": ("Coloured tag for marking objects", "P1-15"),
    "guide_objects/texture": ("Texture definition (PBR maps) for rendering", "P11-05"),
    "guide_objects/visual_object": ("Imported visual 3D object placed in the scene", "P11-05"),
    # ---- loading ----
    "loading/action": ("Action grouping load cases with category per standard and acting type", "P5-01"),
    "loading/action_combination": ("Action combination expression per design situation", "P5-05"),
    "loading/combination_wizard": ("Combination wizard: how combinations are generated (LCO/RCO, stability, imperfections, initial state)", "P5-03, P5-04"),
    "loading/design_situation": ("Design situation per standard and add-on activation", "P5-02"),
    "loading/load_case": ("Load case: analysis type, settings references, self-weight, category, imperfection, initial state, stages", "P5-01, P8-08"),
    "loading/load_combination": ("Load combination: weighted load cases, analysis type and settings, initial state", "P5-05"),
    "loading/relationship_between_load_cases": ("Inclusive/exclusive relationships among load cases for combinatorics", "P5-03"),
    "loading/result_combination": ("Result combination (envelopes, superposition, SRSS) of cases/combinations", "P5-05, P7-04"),
    "loading/static_analysis_settings": ("Static analysis settings: linear / 2nd order / large deformation, iteration method, tolerances", "P2-03, P6-01, P6-02"),
    "loading/stability_analysis_settings": ("Stability analysis settings: eigenvalue or incremental method, number of modes, solver", "P8-01, P8-02"),
    "loading/modal_analysis_settings": ("Modal analysis settings: number of modes, mass conversion, mass matrix, solver", "P8-03"),
    "loading/spectral_analysis_settings": ("Response spectrum settings: modal and directional combination rules, missing masses", "P8-04"),
    "loading/time_history_analysis_settings": ("Time history settings: method (modal/Newmark/explicit), time steps, damping", "P8-05, P8-06"),
    "loading/pushover_analysis_settings": ("Pushover settings: capacity curve end criteria, control node, load increments", "P8-07"),
    "loading/optimization_settings": ("Optimization settings: target value, optimizer type, sensitivity", "P11-03"),
    "loading/wind_simulation_analysis_settings": ("CFD wind simulation solver settings (mesh, turbulence, iterations)", "P11-08"),
    # ---- loads ----
    "loads/nodal_load": ("Nodal load: force, moment, components, mass; specific directions", "P2-05"),
    "loads/member_load": ("Member load: ~20 load types x ~12 distributions (force, moment, temperature, strain, displacement, prestress, coating, form-finding ...)", "P2-04, P2-13, P6-11"),
    "loads/member_set_load": ("Member set load: same catalogue as member loads, applied along a set", "P5-06"),
    "loads/imposed_nodal_deformation": ("Imposed nodal displacement/rotation", "P2-05"),
    "loads/additional_foundation_load": ("Additional load acting on an isolated foundation (concentrated/line/surface/earth/water)", "P9-10"),
    # ---- load wizards ----
    "load_wizards/snow_load": ("Snow load generator for mono/duopitch roofs per standard and snow zone", "P5-09"),
    "load_wizards/wind_load": ("Wind load generator for walls/roofs/canopies per standard", "P5-10"),
    "load_wizards/wind_profile": ("Wind profile (inlet velocity/turbulence) for the CFD wind simulation", "P11-08"),
    "load_wizards/wind_rose": ("Wind rose: set of wind directions and their factors", "P5-10, P11-08"),
    "load_wizards/wind_simulation": ("Wind simulation case generator: profile, directions, target load cases", "P11-08"),
    "load_wizards/member_loads_from_area_load": ("Generator: member loads from an area load over a planar cell", "P5-07"),
    "load_wizards/member_loads_from_free_line_load": ("Generator: member loads from a free line load", "P5-08"),
    "load_wizards/moving_load": ("Moving loads along lanes/members generating load cases", "P5-11"),
    "load_wizards/load_model": ("Load model (vehicle/load train components) used by moving loads", "P5-11"),
    "load_wizards/import_support_reactions": ("Import support reactions of another model as loads", "P5-12"),
    # ---- imperfections ----
    "imperfections/imperfection_case": ("Imperfection case: local, sway table, notional loads, from buckling/eigen mode or static deformation", "P6-06"),
    "imperfections/member_imperfection": ("Member imperfection: initial bow / sway, values per standard", "P6-06"),
    "imperfections/member_set_imperfection": ("Member set imperfection: initial bow / sway along a set", "P6-06"),
    # ---- dynamic loads ----
    "dynamic_loads/accelerogram": ("Accelerogram (library or user table)", "P8-05"),
    "dynamic_loads/response_spectrum": ("Response spectrum (per standard parameters, user table, from accelerogram)", "P8-04"),
    "dynamic_loads/time_diagram": ("Time diagram (table or function) for time history loads", "P8-05"),
    # ---- calculation diagrams ----
    "calculation_diagrams/calculation_diagram": ("User-defined diagram plotting results vs. load factor/time/increments (incl. polar, story, ADRS)", "P7-08"),
    # ---- global parameters ----
    "global_parameters/global_parameter": ("Global parameter (value or formula) referenced in inputs", "P11-02"),
    # ---- steel ----
    "steel_design/steel_effective_lengths": ("Effective lengths / buckling factors per member for steel design (nodal supports table)", "P9-01, P9-03"),
    "steel_design/steel_boundary_conditions": ("Boundary conditions (supports, hinges, warping) for LTB analysis of a member", "P9-01"),
    "steel_design/steel_member_local_cross_section_reduction": ("Local section reductions (holes, notches) along a member", "P9-02"),
    "steel_design/steel_member_transverse_weld": ("Transverse welds along a member (design reductions)", "P9-02"),
    "steel_design_objects/steel_design_uls_configuration": ("Steel ULS configuration per standard (EC3, AISC, BS, GB, SIA, CSA, ...)", "P9-01, P9-03"),
    "steel_design_objects/steel_design_sls_configuration": ("Steel SLS configuration per standard (deflection limits)", "P9-02, P9-03"),
    "steel_design_objects/steel_design_fr_configuration": ("Steel fire resistance configuration (EC3-1-2, GB, NTC)", "P9-02"),
    "steel_design_objects/steel_design_seismic_configuration": ("Steel seismic configuration (AISC 341, CSA)", "P9-02, P9-03"),
    # ---- concrete ----
    "concrete_design_objects/concrete_design_uls_configuration": ("Concrete ULS configuration per standard (EC2, ACI, CSA, IS, NTC, SP, GB)", "P9-04"),
    "concrete_design_objects/concrete_design_sls_configuration": ("Concrete SLS configuration (stress, crack, deflection limits)", "P9-05"),
    "concrete_design_objects/concrete_design_fr_configuration": ("Concrete fire resistance configuration", "P9-05"),
    "concrete_design_objects/concrete_design_seismic_configuration": ("Concrete seismic configuration (ductility classes)", "P9-05"),
    "concrete_design_objects/concrete_effective_lengths": ("Effective lengths for concrete column slenderness", "P9-04"),
    "reinforcement/reinforcement_set": ("Reinforcement set: longitudinal/shear reinforcement layout assigned to members", "P9-04"),
    "reinforcement/concrete_durability": ("Durability / exposure classes and concrete cover per member", "P9-04, P9-05"),
    # ---- timber ----
    "timber_design/timber_effective_lengths": ("Effective lengths for timber design", "P9-06"),
    "timber_design/timber_member_local_cross_section_reduction": ("Local reductions (notches, holes) in timber members", "P9-06"),
    "timber_design/timber_moisture_class": ("Moisture class assignment (non-EN standards)", "P9-06"),
    "timber_design/timber_service_class": ("Service class assignment", "P9-06"),
    "timber_design/timber_service_conditions": ("Service conditions (moisture, temperature, treatment) for NDS/CSA style standards", "P9-06"),
    "timber_design/timber_screw_type": ("Self-tapping screw type used as reinforcement in timber design", "P9-06"),
    "timber_design_objects/timber_design_uls_configuration": ("Timber ULS configuration per standard (EC5, NDS, CSA, GB, SIA, SANS, ...)", "P9-06"),
    "timber_design_objects/timber_design_sls_configuration": ("Timber SLS configuration (deflection limits)", "P9-06"),
    "timber_design_objects/timber_design_fr_configuration": ("Timber fire resistance configuration", "P9-06"),
    # ---- aluminum ----
    "aluminum_design/aluminum_effective_lengths": ("Effective lengths for aluminum design", "P9-07"),
    "aluminum_design/aluminum_boundary_conditions": ("Boundary conditions for aluminum LTB analysis", "P9-07"),
    "aluminum_design/aluminum_member_local_cross_section_reduction": ("Local section reductions in aluminum members", "P9-07"),
    "aluminum_design/aluminum_member_transverse_weld": ("Transverse welds / heat-affected zones in aluminum members", "P9-07"),
    "aluminum_design_objects/aluminum_design_uls_configuration": ("Aluminum ULS configuration per standard (EC9, ADM, GB, CSA)", "P9-07"),
    "aluminum_design_objects/aluminum_design_sls_configuration": ("Aluminum SLS configuration", "P9-07"),
    # ---- foundations / geotechnics ----
    "concrete_foundations/isolated_foundation": ("Isolated foundation (pad, bucket, pocket, ...) with geometry, reinforcement and soil", "P9-10"),
    "foundation_design_objects/concrete_design_configuration": ("Foundation concrete design configuration", "P9-10"),
    "foundation_design_objects/geotechnical_design_configuration": ("Foundation geotechnical design configuration (EC7)", "P9-10"),
    "foundation_design_objects/seismic_design_configuration": ("Foundation seismic design configuration", "P9-10"),
    "geotechnical_analysis/borehole": ("Borehole with soil layers and groundwater level", "P9-10"),
    # ---- craneway ----
    "craneway_design/craneway": ("Craneway girder definition (crane type, girders, buffers, configurations)", "P9-11"),
    "craneway_design/crane": ("Crane assigned to craneways", "P9-11"),
    # ---- digital twins ----
    "digital_twins/digital_twins/sensor": ("Sensor at a point/node with measurements and limits", "P11-07"),
    "digital_twins/digital_twins/sensor_set": ("Set of sensors with statistical evaluation", "P11-07"),
    "digital_twins/digital_twins/sensor_value_definition": ("Definition of a measured quantity and its link to computed results", "P11-07"),
    # ---- wind simulation ----
    "wind_simulation/wind_simulation_settings": ("Global CFD wind simulation settings (shrink-wrap, terrain, level of detail)", "P11-08"),
    "types_for_wind_simulation/roughness_and_permeability": ("Surface roughness / permeability properties for CFD", "P11-08"),
    "types_for_wind_simulation/shrink_wrapping": ("Shrink-wrapping mesh simplification for CFD", "P11-08"),
    # ---- misc ----
    "ifc_objects/ifc_file_model_object": ("Imported IFC file placed in the model (transform, axis mapping)", "P10-01"),
    "ifc_objects/ifc_model_object": ("Single object from an imported IFC file (convertible to members)", "P10-01"),
    "layout_and_drawing/drawing_page": ("Drawing page/sheet with items (views, tables, text, images) and title block", "P7-09"),
    "print_pictures/print_pictures_settings": ("Settings of pictures inserted into the report", "P7-06, P7-07"),
    "graphic_export/graphic_export_rstab": ("Graphic export to image file: colour scale, quality, frame, mode", "P7-07"),
    "manipulation/manipulation": ("Enums for move/rotate/mirror requests", "P3-06"),
    "conversion_tables/conversion_tables": ("Conversion tables mapping foreign material/section names to library entries", "P10-06"),
    "results/results_type": ("Catalogue of queryable result types per analysis (incl. stress-strain results)", "P2-06, P2-07, P7-01, P7-03, P9-12"),
    "results/result_table": ("Catalogue of result tables (analysis + design add-ons)", "P7-03, P9-13"),
    "results/results_query": ("Result query with column filters and axis system choice", "P7-01"),
    "results/settings/result_settings": ("Result settings: member axes system, support CS, contour type", "P7-02"),
}

# application.proto rpc -> (our description, Bar feature / task)
RPC_META: dict[str, tuple[str, str]] = {
    "create_model": ("Create a new empty model", "P1-10, P10-05"),
    "open_model": ("Open a model file", "P1-10, P10-05"),
    "save_model": ("Save model, optionally to a new path", "P1-10, P10-05"),
    "close_model": ("Close one model", "P10-05"),
    "close_all_models": ("Close every open model", "P10-05"),
    "get_active_model": ("Return the active model id", "P3-01, P10-05"),
    "set_active_model": ("Make a model the active one", "P3-01, P10-05"),
    "close_application": ("Shut down the application", "P10-05"),
    "get_model_list": ("List open models", "P10-05"),
    "get_application_info": ("Application name/version info", "P10-05"),
    "get_subscription_info": ("API licence/subscription info (no Bar equivalent needed)", "—"),
    "close_connection": ("Close the API session", "P10-05"),
    "get_object_impl": ("Read one object of any type", "P1-02, P10-05"),
    "get_object_list_impl": ("Read many objects", "P1-02, P10-05"),
    "get_object_table_impl": ("Read an object type as a table", "P3-08, P10-05"),
    "set_object_table_impl": ("Write an object type as a table (bulk edit)", "P3-08, P10-05"),
    "create_object_impl": ("Create one object", "P1-03, P10-05"),
    "create_object_list_impl": ("Create many objects", "P1-03, P10-05"),
    "update_object_impl": ("Modify one object", "P1-03, P10-05"),
    "update_object_list_impl": ("Modify many objects", "P1-03, P10-05"),
    "delete_object_impl": ("Delete one object", "P1-03, P10-05"),
    "delete_object_list_impl": ("Delete many objects", "P1-03, P10-05"),
    "delete_all_objects": ("Clear the model", "P1-03, P10-05"),
    "calculate_all": ("Run all calculations", "P1-11, P2-03"),
    "calculate_specific": ("Calculate selected load cases / combinations / add-ons", "P1-11"),
    "has_results": ("Check whether results exist for a loading", "P7-01"),
    "get_results_impl": ("Query results by result type with filters", "P7-01"),
    "get_result_table_impl": ("Read a predefined result table (analysis or design)", "P7-03, P9-13"),
    "plausibility_check": ("Run model plausibility check", "P1-09"),
    "get_object_id_list": ("List object ids, optionally by type", "P1-02"),
    "get_model_main_parameters": ("Model identity (name, id, path)", "P1-04"),
    "generate_combinations": ("Run the combination wizard", "P5-03"),
    "convert_objects_impl": ("Convert IFC objects into members (straight/curved)", "P10-01"),
    "get_base_data": ("Read model base data", "P1-04"),
    "set_base_data": ("Write model base data", "P1-04"),
    "import_from_impl": ("Import from file (IFC, XML, section files ...)", "P10-01, P10-02"),
    "export_to_impl": ("Export to file (IFC, glTF/GLB, Python script, CSV tables ...)", "P10-01, P10-02, P10-07"),
    "export_printout_report_to_impl": ("Export a printout report (PDF ...)", "P7-06"),
    "print_graphics_to_file": ("Render the current graphic to an image file", "P7-07"),
    "select_objects_impl": ("Select objects in the GUI", "P3-04"),
    "get_wind_simulation": ("Read CFD wind simulation settings", "P11-08"),
    "set_wind_simulation": ("Write CFD wind simulation settings", "P11-08"),
    "get_design_settings": ("Read global settings of a design add-on", "P9-13"),
    "set_design_settings": ("Write global settings of a design add-on", "P9-13"),
    "get_objects_to_design": ("Read which objects each add-on designs", "P9-13"),
    "set_objects_to_design": ("Set which objects each add-on designs", "P9-13"),
    "get_objects_to_exclude": ("Read objects excluded from solving per loading", "P6-08"),
    "set_objects_to_exclude": ("Set objects excluded from solving per loading", "P6-08"),
    "create_printout_report": ("Create a printout report", "P7-06"),
    "get_printout_report_info_list": ("List printout reports", "P7-06"),
    "move_objects_impl": ("Move/copy objects", "P3-06"),
    "rotate_objects_impl": ("Rotate/copy objects", "P3-06"),
    "mirror_objects_impl": ("Mirror/copy objects", "P3-06"),
    "get_conversion_tables": ("Read material/section conversion tables", "P10-06"),
    "set_conversion_tables": ("Write material/section conversion tables", "P10-06"),
}

# Proposed new tasks: key -> (phase, description, weight, evidence list).
# The final IDs are assigned at generation time to the next free numbers of each phase
# (read from TASKLIST.md when given), so the keys below are only placeholders.
# All proposals from the first run were merged into TASKLIST.md on 2026-12-05.
# Add new ones here as ("NEW:Pn-NN", phase, description, weight, evidence).
NEW_TASKS: list[tuple[str, str, str, int, str]] = []

BOILERPLATE = {
    "no", "user_defined_name_enabled", "name", "comment", "is_generated", "generating_object_info",
    "id_for_export_import", "metadata_for_export_import",
}

MAX_FIELDS = 40
MAX_ENUM_VALUES = 24
MAX_ENUMS_PER_OBJECT = 45
PLACEHOLDER_VALUES = ("UNKNOWN", "UNSPECIFIED", "INVALID")


# =============================================================================
# Helpers
# =============================================================================

def camel_to_upper_snake(name: str) -> str:
    s = re.sub(r"(?<=[a-z0-9])([A-Z])", r"_\1", name)
    s = re.sub(r"(?<=[A-Z])([A-Z][a-z])", r"_\1", s)
    return s.upper()


def common_prefix(strings: list[str]) -> str:
    if not strings:
        return ""
    lo, hi = min(strings), max(strings)
    i = 0
    while i < len(lo) and i < len(hi) and lo[i] == hi[i]:
        i += 1
    return lo[:i]


def strip_enum_values(en: Enum) -> list[str]:
    """Return enum value names with their redundant prefix removed (for readability)."""
    vals = [v for v, _ in en.values]
    pre = camel_to_upper_snake(en.name) + "_"
    if len(vals) > 0 and all(v.startswith(pre) and len(v) > len(pre) for v in vals):
        vals = [v[len(pre):] for v in vals]
    elif len(vals) > 1:
        vals = _strip_common_prefix(vals)
    # long enums (e.g. standard editions) often carry a second shared prefix/suffix
    real = [v for v in vals if not is_placeholder(v)]
    if len(real) >= 8:
        trimmed = _strip_common_suffix(_strip_common_prefix(real))
        mapping = dict(zip(real, trimmed))
        vals = [mapping.get(v, v) for v in vals]
    return vals


def _strip_common_prefix(vals: list[str]) -> list[str]:
    cut = common_prefix(vals).rfind("_") + 1
    if cut > 0 and all(len(v) > cut for v in vals):
        return [v[cut:] for v in vals]
    return vals


def _strip_common_suffix(vals: list[str]) -> list[str]:
    rev = _strip_common_prefix([v[::-1] for v in vals])
    return [v[::-1] for v in rev]


def is_placeholder(value: str) -> bool:
    return any(value.endswith(p) for p in PLACEHOLDER_VALUES)


def iter_enums(msg: Message, path: str = ""):
    """Yield (owner path, enum) for all enums in a message tree."""
    here = f"{path}.{msg.name}" if path else msg.name
    for en in msg.enums:
        yield here, en
    for sub in msg.messages:
        yield from iter_enums(sub, here)


def count_tree(msg: Message) -> tuple[int, int, int]:
    f, e, n = len(msg.fields), len(msg.enums), 0
    for sub in msg.messages:
        a, b, c = count_tree(sub)
        f, e, n = f + a, e + b, n + 1 + c
    return f, e, n


def group_of(rel: str) -> str:
    parts = rel.split("/")
    return parts[0] if len(parts) > 1 else "(root)"


def anchor(rel: str) -> str:
    return "obj-" + re.sub(r"[^a-z0-9]+", "-", rel.lower()).strip("-")


def primary_message(pf: ProtoFile, stem: str) -> Message | None:
    want = "".join(p.capitalize() for p in stem.split("_")).lower()
    for m in pf.messages:
        if m.name.lower() == want:
            return m
    return pf.messages[0] if len(pf.messages) == 1 else None


def task_sort_key(tid: str) -> tuple[int, int]:
    m = re.match(r"P(\d+)-(\d+)", tid)
    return (int(m.group(1)), int(m.group(2))) if m else (999, 0)


def md_escape(text: str) -> str:
    return text.replace("|", "\\|")


def read_tasklist(path: Path | None) -> tuple[set[str], dict[str, int]]:
    """Return (existing task IDs, last used number per phase)."""
    ids: set[str] = set()
    last: dict[str, int] = {}
    if path is None or not path.exists():
        return ids, last
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*- \[.\] (P(\d+)-(\d+))\b", line)
        if m:
            ids.add(m.group(1))
            ph = f"P{m.group(2)}"
            last[ph] = max(last.get(ph, 0), int(m.group(3)))
    return ids, last


# =============================================================================
# Generation
# =============================================================================

class Inventory:
    def __init__(self, root: Path, tasklist: Path | None):
        self.root = root
        self.files: dict[str, ProtoFile] = {}
        for p in sorted(root.rglob("*.proto")):
            rel = p.relative_to(root).as_posix()[: -len(".proto")]
            self.files[rel] = parse_proto(p)
        self.task_ids, last = read_tasklist(tasklist)
        # assign final IDs to proposals: next free number per phase
        self.new_id: dict[str, str] = {}
        counters = dict(last)
        for key, phase, *_ in NEW_TASKS:
            if not last:  # no TASKLIST given: keep the placeholder number
                self.new_id[key] = key.split(":", 1)[1]
                continue
            counters[phase] = counters.get(phase, 0) + 1
            self.new_id[key] = f"{phase}-{counters[phase]:02d}"

    # -- task mapping helpers -------------------------------------------
    def resolve_tasks(self, spec: str) -> str:
        out = []
        for tok in [t.strip() for t in spec.split(",") if t.strip()]:
            if tok.startswith("NEW:"):
                out.append(f"**{self.new_id.get(tok, tok[4:])}** (new)")
            else:
                out.append(tok)
        return ", ".join(out) if out else "—"

    def meta(self, rel: str) -> tuple[str, str]:
        return META.get(rel, ("(no description yet)", "—"))

    def objects(self) -> list[str]:
        """Proto files that define a model object (i.e. have a primary message)."""
        res = []
        for rel, pf in self.files.items():
            if rel in ("all", "application"):
                continue
            res.append(rel)
        return res

    # -- markdown: objects.md ------------------------------------------
    def render_objects(self) -> str:
        L: list[str] = []
        L.append("# RSTAB 9 API feature inventory — objects")
        L.append("")
        L.append("> Generated by `tools/extract_inventory.py` from the public gRPC schema installed with RSTAB 9.16")
        L.append("> (`tools/WebServiceGrpc/proto/dlubal/api/rstab`). Only identifiers (object, field and option")
        L.append("> names) are listed; all descriptions are our own (clean-room policy, `docs/RE_POLICY.md`).")
        L.append("> Do not edit by hand — edit the script's `META`/`NEW_TASKS` tables and regenerate.")
        L.append("")
        L.append("Conventions: *fields* = parameter names of the object's main message (boilerplate such as")
        L.append("`no`, `name`, `comment`, export ids omitted); enum option prefixes are stripped; identical")
        L.append("enums inside one object are merged (\"same as\"). **Bold** task IDs marked *(new)* are")
        L.append("proposals from `objects_summary.md` that are not yet in TASKLIST.")
        L.append("")
        L.append("## Contents")
        L.append("")
        L.append("- [Application API calls (application.proto)](#application-api)")
        by_group = self._by_group()
        for g, desc in GROUPS:
            if g in by_group:
                L.append(f"- [{g}](#grp-{anchor(g)[4:]}) — {desc} ({len(by_group[g])})")
        for g in sorted(set(by_group) - {g for g, _ in GROUPS}):
            L.append(f"- [{g}](#grp-{anchor(g)[4:]}) ({len(by_group[g])})")
        L.append("")

        # application
        L.append('<a id="application-api"></a>')
        L.append("## Application API calls (application.proto)")
        L.append("")
        L.append("| RPC | Request → Response | What it does | Bar task |")
        L.append("|---|---|---|---|")
        app = self.files.get("application")
        if app:
            for svc, rpcs in app.services.items():
                for r in rpcs:
                    desc, task = RPC_META.get(r.name, ("(not described yet)", "—"))
                    L.append(f"| `{r.name}` | `{r.request.split('.')[-1]}` → `{r.response.split('.')[-1]}` | "
                             f"{md_escape(desc)} | {self.resolve_tasks(task)} |")
        L.append("")

        ordered_groups = [g for g, _ in GROUPS if g in by_group] + sorted(set(by_group) - {g for g, _ in GROUPS})
        for g in ordered_groups:
            desc = dict(GROUPS).get(g, "")
            L.append(f'<a id="grp-{anchor(g)[4:]}"></a>')
            L.append(f"## {g}")
            L.append("")
            if desc:
                L.append(f"*{desc}.*")
                L.append("")
            L.append("| Object (file) | Main message | Purpose | Fields / enums | Bar task |")
            L.append("|---|---|---|---|---|")
            for rel in by_group[g]:
                pf = self.files[rel]
                stem = rel.split("/")[-1]
                msg = primary_message(pf, stem)
                purpose, task = self.meta(rel)
                if msg:
                    f, e, _ = count_tree(msg)
                    counts = f"{len(msg.fields)} ({f} incl. tables) / {e}"
                    mname = f"`{msg.name}`"
                else:
                    e = len(pf.enums) + sum(len(list(iter_enums(m))) for m in pf.messages)
                    counts = f"— / {e}"
                    mname = ", ".join(f"`{m.name}`" for m in pf.messages[:4]) or "*(enums only)*"
                L.append(f"| [{stem}](#{anchor(rel)}) | {mname} | {md_escape(purpose)} | {counts} | "
                         f"{self.resolve_tasks(task)} |")
            L.append("")
            for rel in by_group[g]:
                L.extend(self._render_object(rel))
        return "\n".join(L) + "\n"

    def _by_group(self) -> dict[str, list[str]]:
        res: dict[str, list[str]] = {}
        for rel in self.objects():
            res.setdefault(group_of(rel), []).append(rel)
        return res

    def _render_object(self, rel: str) -> list[str]:
        pf = self.files[rel]
        stem = rel.split("/")[-1]
        msg = primary_message(pf, stem)
        purpose, task = self.meta(rel)
        L = [f'<a id="{anchor(rel)}"></a>', f"### {rel}", ""]
        L.append(f"- **Purpose:** {purpose}")
        L.append(f"- **Bar task:** {self.resolve_tasks(task)}")
        enums: list[tuple[str, Enum]] = []
        enums += [("(file)", en) for en in pf.enums]
        if msg:
            fields = [fl for fl in msg.fields if fl.name not in BOILERPLATE]
            shown = fields[:MAX_FIELDS]
            names = []
            for fl in shown:
                n = fl.name + ("[]" if fl.repeated else "")
                names.append(f"`{n}`")
            more = f" … (+{len(fields) - len(shown)} more)" if len(fields) > len(shown) else ""
            L.append(f"- **Fields ({len(fields)}):** " + ", ".join(names) + more)
            tables = [fl for fl in msg.fields if fl.type.endswith("Table")]
            if tables:
                sub = {m.name: m for m in msg.messages}
                parts = []
                for fl in tables:
                    tmsg = sub.get(fl.type)
                    rowcols = "?"
                    if tmsg and tmsg.fields:
                        row = sub.get(tmsg.fields[0].type) or next(
                            (m for m in tmsg.messages if m.name == tmsg.fields[0].type), None)
                        if row:
                            rowcols = str(len(row.fields))
                    parts.append(f"`{fl.name}` ({rowcols} cols)")
                L.append("- **Tables:** " + ", ".join(parts))
            refs = sorted({r.replace("OBJECT_TYPE_", "").lower() for fl in msg.fields for r in fl.refs})
            if refs:
                L.append("- **References:** " + ", ".join(refs))
            enums += list(iter_enums(msg))
        else:
            for m in pf.messages:
                fl = [f"`{x.name}`" for x in m.fields if x.name not in BOILERPLATE][:MAX_FIELDS]
                L.append(f"- **Message `{m.name}`:** " + (", ".join(fl) if fl else "*(no fields)*"))
                enums += list(iter_enums(m))
        L.extend(self._render_enums(enums))
        L.append("")
        return L

    def _render_enums(self, enums: list[tuple[str, Enum]]) -> list[str]:
        if not enums:
            return []
        L = [f"- **Enums ({len(enums)}):**"]
        seen: dict[tuple[str, ...], str] = {}
        dup: dict[str, list[str]] = {}
        unique: list[tuple[str, Enum, list[str]]] = []
        for owner, en in enums:
            vals = strip_enum_values(en)
            key = tuple(vals)
            if key in seen and len(vals) > 1:
                dup.setdefault(seen[key], []).append(en.name)
                continue
            seen[key] = en.name
            unique.append((owner, en, vals))
        for i, (owner, en, vals) in enumerate(unique):
            if i >= MAX_ENUMS_PER_OBJECT:
                rest = [e.name for _, e, _ in unique[i:]]
                L.append(f"  - … {len(rest)} more enums: " + ", ".join(f"`{n}`" for n in rest))
                break
            real = [v for v in vals if not is_placeholder(v)]
            shown = real[:MAX_ENUM_VALUES]
            more = f" … (+{len(real) - len(shown)} more)" if len(real) > len(shown) else ""
            where = "" if owner.count(".") == 0 else f" (in `{owner.split('.', 1)[1]}`)"
            same = dup.get(en.name)
            same_txt = f" — same as: {', '.join(f'`{s}`' for s in same)}" if same else ""
            L.append(f"  - `{en.name}`{where} [{len(real)}]: " + ", ".join(shown) + more + same_txt)
        return L

    # -- markdown: objects_summary.md -----------------------------------
    def render_summary(self) -> str:
        by_group = self._by_group()
        L: list[str] = ["# RSTAB 9 API inventory — summary", ""]
        L.append("> Generated by `tools/extract_inventory.py`. Detail: [objects.md](objects.md).")
        L.append("")
        L.append("## Contents")
        L.append("")
        L.append("- [Counts per group](#counts)")
        L.append("- [Standards breadth (base data)](#standards)")
        L.append("- [Result catalogues](#results)")
        L.append("- [Object types without a schema message](#orphans)")
        L.append("- [Not covered by TASKLIST — proposed tasks](#uncovered)")
        L.append("- [Task ID check](#taskcheck)")
        L.append("")
        tot_files = tot_fields = tot_enums = tot_vals = 0
        L.append('<a id="counts"></a>')
        L.append("## Counts per group")
        L.append("")
        L.append("| Group | Files | Fields (incl. nested tables) | Enums | Enum options |")
        L.append("|---|---:|---:|---:|---:|")
        ordered = [g for g, _ in GROUPS if g in by_group] + sorted(set(by_group) - {g for g, _ in GROUPS})
        for g in ordered:
            nf = fsum = esum = vsum = 0
            for rel in by_group[g]:
                pf = self.files[rel]
                nf += 1
                for m in pf.messages:
                    f, e, _ = count_tree(m)
                    fsum += f
                    esum += e
                    vsum += sum(len(en.values) for _, en in iter_enums(m))
                esum += len(pf.enums)
                vsum += sum(len(en.values) for en in pf.enums)
            L.append(f"| [{g}](objects.md#grp-{anchor(g)[4:]}) | {nf} | {fsum} | {esum} | {vsum} |")
            tot_files += nf
            tot_fields += fsum
            tot_enums += esum
            tot_vals += vsum
        app = self.files.get("application")
        n_rpc = sum(len(r) for r in app.services.values()) if app else 0
        L.append(f"| **Total** | **{tot_files}** | **{tot_fields}** | **{tot_enums}** | **{tot_vals}** |")
        L.append("")
        L.append(f"Plus `application.proto`: {n_rpc} RPC calls. Total .proto files parsed: {len(self.files)}.")
        L.append("")

        # standards
        L.append('<a id="standards"></a>')
        L.append("## Standards breadth (base data)")
        L.append("")
        L.append("Number of standard editions/national annexes and standard groups selectable per area")
        L.append("(drives P5-03/P5-04, P5-09/P5-10, P8-04, P9-xx and P11-06):")
        L.append("")
        L.append("| Area (enum) | Editions / NAs | Groups |")
        L.append("|---|---:|---:|")
        base = self.files.get("base_data")
        if base:
            allen = {en.name: en for m in base.messages for _, en in iter_enums(m)}
            for name, en in sorted(allen.items()):
                if name.endswith("Standard") and name + "Group" in allen:
                    n = len([v for v in en.values if not is_placeholder(v[0])])
                    g = len([v for v in allen[name + "Group"].values if not is_placeholder(v[0])])
                    L.append(f"| {name} | {n} | {g} |")
            for extra in ("LoadWizardZone", "CountryIso", "ModelType"):
                if extra in allen:
                    n = len([v for v in allen[extra].values if not is_placeholder(v[0])])
                    L.append(f"| {extra} | {n} | — |")
        L.append("")
        for name in ("SteelDesignStandardGroup", "ConcreteDesignStandardGroup", "TimberDesignStandardGroup",
                     "AluminumDesignStandardGroup", "DynamicAnalysisStandardGroup", "LoadWizardStandardGroup"):
            if base and name in allen:
                vals = [v.removesuffix("_STANDARD_GROUP") for v in strip_enum_values(allen[name]) if not is_placeholder(v)]
                L.append(f"- **{name}:** " + ", ".join(vals))
        L.append("")

        # results
        L.append('<a id="results"></a>')
        L.append("## Result catalogues")
        L.append("")
        rt = self.files.get("results/results_type")
        tb = self.files.get("results/result_table")
        if rt and rt.enums:
            vals = [v for v, _ in rt.enums[0].values if not is_placeholder(v)]
            L.append(f"`ResultsType`: {len(vals)} queryable result types, by analysis prefix:")
            L.append("")
            L.extend(self._prefix_counts(vals, ["STATIC_ANALYSIS", "STABILITY_NONLINEAR_ANALYSIS", "STABILITY_ANALYSIS",
                                                "MODAL_ANALYSIS", "SPECTRAL_ANALYSIS", "TIME_HISTORY_ANALYSIS",
                                                "PUSH_OVER_ANALYSIS", "PUSHOVER_ANALYSIS"]))
            L.append("")
        if tb and tb.enums:
            vals = [v for v, _ in tb.enums[0].values if not is_placeholder(v)]
            L.append(f"`ResultTable`: {len(vals)} predefined result tables, by prefix:")
            L.append("")
            L.extend(self._prefix_counts(vals, None))
            L.append("")

        # orphans
        L.append('<a id="orphans"></a>')
        L.append("## Object types without a schema message")
        L.append("")
        ot = self.files.get("object_type")
        if ot and ot.enums:
            stems = {rel.split("/")[-1] for rel in self.files}
            orphans = []
            for v, _ in ot.enums[0].values:
                s = v.replace("OBJECT_TYPE_", "").lower()
                if is_placeholder(v):
                    continue
                if s not in stems:
                    orphans.append(s)
            L.append(f"`ObjectType` lists {len(ot.enums[0].values) - 1} types; these have no own message in")
            L.append("the RSTAB schema (internal/aggregate types, or objects only exposed via settings calls):")
            L.append("")
            L.append(", ".join(f"`{o}`" for o in orphans) if orphans else "*(none)*")
            L.append("")

        # uncovered
        L.append('<a id="uncovered"></a>')
        L.append("## Not covered by TASKLIST — proposed tasks")
        L.append("")
        L.append("Objects/options found in the schema that no existing TASKLIST task covers. Proposed task")
        L.append("lines (IDs = next free numbers in each phase at generation time):")
        L.append("")
        L.append("```")
        for key, phase, desc, w, _ev in NEW_TASKS:
            wtxt = f" {{w={w}}}" if w > 1 else ""
            L.append(f"- [ ] {self.new_id[key]} {desc}{wtxt}")
        L.append("```")
        L.append("")
        L.append("| Proposed | Evidence in schema | Objects mapped to it |")
        L.append("|---|---|---|")
        for key, phase, desc, w, ev in NEW_TASKS:
            objs = [rel.split("/")[-1] for rel, (_, t) in META.items() if key in t]
            rpcs = [r for r, (_, t) in RPC_META.items() if key in t]
            mapped = ", ".join(f"`{o}`" for o in objs + rpcs) or "(options inside other objects)"
            L.append(f"| {self.new_id[key]} | {md_escape(ev)} | {mapped} |")
        L.append("")
        L.append("Other notable options inside covered objects (fold into existing tasks when specified):")
        L.append("")
        for line in NOTES:
            L.append(f"- {line}")
        L.append("")

        # task check
        L.append('<a id="taskcheck"></a>')
        L.append("## Task ID check")
        L.append("")
        used = set()
        for _, t in list(META.values()) + list(RPC_META.values()):
            used |= {x.strip() for x in t.split(",") if x.strip() and not x.strip().startswith("NEW:") and x.strip() != "—"}
        if self.task_ids:
            missing = sorted(used - self.task_ids, key=task_sort_key)
            unused = sorted(self.task_ids - used, key=task_sort_key)
            L.append(f"- Task IDs referenced by the mapping but missing in TASKLIST: {', '.join(missing) or 'none'}")
            L.append(f"- TASKLIST tasks with no schema object mapped (process/infra/GUI/standards tasks are expected here): "
                     f"{', '.join(unused) or 'none'}")
        else:
            L.append("- TASKLIST.md not supplied; check skipped.")
        unmapped = [rel for rel in self.objects() if rel not in META]
        L.append(f"- Schema files without a META entry: {', '.join(unmapped) or 'none'}")
        rpc_unmapped = [r.name for svc in (app.services.values() if app else []) for r in svc if r.name not in RPC_META]
        L.append(f"- RPCs without a description: {', '.join(rpc_unmapped) or 'none'}")
        L.append("")
        return "\n".join(L) + "\n"

    @staticmethod
    def _prefix_counts(vals: list[str], prefixes: list[str] | None) -> list[str]:
        counts: dict[str, int] = {}
        for v in vals:
            key = None
            if prefixes:
                for p in sorted(prefixes, key=len, reverse=True):
                    if v.startswith(p + "_"):
                        key = p
                        break
            if key is None:
                parts = v.split("_")
                key = "_".join(parts[:2]) if len(parts) > 2 else parts[0]
            counts[key] = counts.get(key, 0) + 1
        return ["| Prefix | Count |", "|---|---:|"] + [f"| `{k}` | {n} |" for k, n in sorted(counts.items())]


# Notable options inside already-covered objects (our own observations).
NOTES: list[str] = [
    "`static_analysis_settings.iterative_method_for_nonlinear_analysis`: Newton-Raphson, combined NR+Picard, Picard, "
    "NR with constant stiffness, NR with post-critical analysis, dynamic relaxation -> P6-01/P6-02.",
    "`time_history_analysis_settings.analysis_type`: linear modal, linear implicit Newmark, **nonlinear explicit** "
    "(+ large deformation). TASKLIST P8-06 says \"nonlinear implicit\" — the schema suggests explicit integration.",
    "`stability_analysis_settings.analysis_type`: eigenvalue, incremental with/without eigenvalue, incremental with "
    "material parameter reduction; 5 eigen solvers -> P8-01/P8-02.",
    "`modal_analysis_settings`: mass matrix diagonal/consistent/unit, neglect masses in supports/selected objects, "
    "mode count by number/effective mass/max frequency -> P8-03.",
    "`load_case.analysis_type` also lists cutting-pattern analysis (membrane, RFEM-only residue) and "
    "multi-modal equivalent loads -> P8-04.",
    "`load_case` contains construction-stage hooks (`CONSIDER_CONSTRUCTION_STAGE`) -> P8-08; bridge load groups "
    "(gr1a/gr2/gr5/gr6) and seismic-weight options per standard -> P5-01/P5-04.",
    "`member.type`: beam, truss, truss-only-N, tension, compression, buckling, cable, rigid, coupling (4 variants), "
    "spring, definable stiffness, damper, buckling-restrained brace, joist -> P2-08 + proposed P2-12.",
    "`member` carries concrete reinforcement (longitudinal/stirrup tables) and prestressing tendons "
    "(pretensioned / post-tensioned bonded / unbonded) -> P9-04; tendons also affect analysis (P2-13).",
    "`member` / `member_set` carry deflection-check settings (direction, reference: undeformed system / segment ends) -> "
    "P9-02/P9-05/P9-06.",
    "`nodal_support` rotational nonlinearity includes `SCAFFOLDING_HINGE` and stiffness diagrams depending on axial "
    "force -> P6-04.",
    "`member_hinge` nonlinearities include friction (4 variants), partial activity, diagrams, plastic bilinear/diagram, "
    "**FEMA 356 and ASCE/SEI 41-17 plastic hinges** (pushover) and scaffolding-coupler hinges -> P6-04, P8-07.",
    "`material.material_type` has 20 families (incl. masonry, gypsum, fabric, foil, FRP, prestressing steel) and "
    "22 material models; RSTAB-relevant subset to be decided in P4-05.",
    "`cross_section`: 13 section types, 184 parametrizations, 111 built-up combinations, cold-formed/welded/glulam/LVL "
    "manufacturing types, creep/shrinkage functions -> P4-03/P4-04 (+ proposed P8-10).",
    "`design_situation` has activation flags for add-ons that have **no RSTAB schema objects** here: tower design, "
    "piping, steel joints, glass, masonry. Steel joints (P9-09) and glass (P9-08) scope must come from the manual/UI.",
    "`design_addons` exposes only stress analysis, steel, concrete, timber, aluminum, concrete foundations "
    "(craneway via its own objects).",
    "Export attributes (shared `common/` schema) list IFC, glTF/GLB, Python-script, CSV table exports and XML / "
    "section-file imports -> P10-01/P10-02 + proposed P10-07.",
]


def main(argv: list[str]) -> int:
    import argparse

    ap = argparse.ArgumentParser(description="Build Bar's feature inventory from the RSTAB gRPC proto schema.")
    ap.add_argument("proto_dir", type=Path, help="path to .../proto/dlubal/api/rstab")
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "docs" / "inventory",
                    help="output directory (default: docs/inventory)")
    ap.add_argument("--tasklist", type=Path, default=Path(__file__).resolve().parent.parent / "TASKLIST.md",
                    help="TASKLIST.md used to number proposed tasks and check IDs")
    args = ap.parse_args(argv)
    if not args.proto_dir.is_dir():
        print(f"error: {args.proto_dir} is not a directory", file=sys.stderr)
        return 2
    inv = Inventory(args.proto_dir, args.tasklist if args.tasklist.exists() else None)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "objects.md").write_text(inv.render_objects(), encoding="utf-8")
    (args.out / "objects_summary.md").write_text(inv.render_summary(), encoding="utf-8")
    print(f"parsed {len(inv.files)} proto files -> {args.out / 'objects.md'}, {args.out / 'objects_summary.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
