# Reference & Reverse-Engineering Policy (clean-room)

**Why:** Bar must be an independent work. RSTAB's EULA and copyright protect its code, databases,
assets and texts. *Functionality* (what a structural program computes, the engineering standards it
implements, the kinds of objects it offers) is not protected — so we reproduce **behaviour**,
verified by black-box comparison, and write all code and data ourselves.

## Sources, by trust level

| Source | Use | Store in repo? |
|---|---|---|
| Engineering standards, textbooks, papers | Algorithms, formulas, clause references | Our own code + references |
| RSTAB online manual & Dlubal public articles | *What* a feature does, inputs/options | Our own summaries in `docs/specs/` + link |
| RSTAB official API (`dlubal.api`, gRPC) | Build models, run calcs, read results (oracle) | Our harness code + our computed golden numbers |
| API `.proto` schema (installed) | Feature/parameter inventory | Our own inventory tables (no proto copies) |
| RSTAB UI (automation, REA UI tools, screenshots, video) | Discover features, options, defaults | Specs in `docs/specs/`; images only in git-ignored `reference/` |
| RSTAB databases (`databases\*.db`) | Names/counts for coverage checklist; spot cross-check of values | Coverage lists only. Data rebuilt from public sources |
| RSTAB binaries | **Not analysed** (no decompile/disassemble/debug/hook) | — |
| RSTAB assets (icons, `.qm`, templates, textures) | **Not used** | — |

## REA tools — allowed set
`observe_native_ui`, `capture_native_ui_scenario`, `trace_native_ui_action`,
`capture_process_scenario` (files/registry/network behaviour only), `inspect_desktop_application`
(inventory only), `inspect_sqlite_database` (schema + counts for coverage lists),
`inspect_pe_resources`/`binary_overview` limited to version/manifest/dependency info.

**Not allowed on Dlubal binaries:** `procedure_pseudo_code`, `batch_decompile`, `decompile_all`,
`analyze_function`, `procedure_assembly`, Frida / gdb / rizin debugging, `trace_native_values`,
`observe_native_calls`.

## When in doubt
Record the question in `docs/DECISIONS.md` (Open questions), pick the conservative route, tell the
user in the session log.
