[Polska wersja](../pl/przeglad_repozytorium.md)

# Repository audit

4 December 2026. Static source review; not full runtime validation.

| Item | Before | Revised |
|---|---|---|
| Art Portal | Automatic OpenXR, external gallery path | Startup choice; procedural gallery fallback |
| Leaves on a Stream | Desktop, missing Vizconnect configuration | OpenXR startup and Quest input; moved to examples |
| Starter | README only | Standalone scene and optional OFF/TTL/NDT markers |
| Student documentation | Mixed languages and placeholder links | Separate en and pl folders with language links |

The instructor reported successful VR operation via Quest Link. This does not establish that all demos, controllers, Air Link or BIOPAC work. Other desktop/HMD/BIOPAC acceptance tests are pending.

Gallery effects may be GPU intensive; original assets are optional and not distributed. BIOPAC markers are implemented only in the starter. TTL uses a configurable LPT I/O address and legacy vizparallel; compatibility, physical timing and receipt remain untested.
