[Polska wersja](../pl/INSTRUKCJA.md)

# XR Living Lab – Open VR Experiences

Open-source research and teaching prototypes using art and virtual reality to support psychological well-being. XR Living Lab, Institute of Psychology, Polish Academy of Sciences (IP PAS).

## Getting started

1. Install [WorldViz Vizard 8.3.1](https://www.worldviz.com/vizard) on Windows. Run scripts in Vizard, not ordinary Python.
2. Fork the repository to your GitHub account and clone your fork (e.g. using GitHub Desktop). For testing only, you can download a ZIP.
3. Open an example script in the Vizard IDE, press F5 and choose Desktop or VR.
4. Choose a starting point:

| Example | Purpose |
|---|---|
| [Minimal starter](../template/en/README.md) | Empty scene with landmarks and optional BIOPAC markers |
| [Art Portal](../examples/art_portal/en/README.md) | Gallery and perceptual effects |
| [Leaves on a Stream](../examples/leaves_on_stream/en/README.md) | Five-minute mindfulness and cognitive defusion exercise |

5. Copy the chosen example or starter into your individual directory under [experiences/students/](../experiences/students/en/README.md). Rename the entry script to `main.py` and follow the [contribution rules](CONTRIBUTING.md).

Submit progress every week by pushing to your project branch and updating one draft pull request. See the [four-session plan](../docs/en/student_workflow.md).

[Environment ideas catalogue](../docs/en/environment_ideas.md)

## Detailed requirements

- [Session 3 – complete experience beta](../docs/en/session_03_requirements.md)
- [Session 4 – final application and evaluation](../docs/en/session_04_requirements.md)

## Documentation

- [Installation, OpenXR and testing](../docs/en/vizard_resources.md)
- [BIOPAC and Wellbeing Challenge protocol](../docs/en/biopac_protocol.md)
- [Experience documentation template](../docs/en/experience_readme_template.md)
- [Asset licensing template](../docs/en/assets_license_template.md)

All three starting points implement desktop and OpenXR modes. PC VR operation via Quest Link has been confirmed; other hardware configurations require testing. Gallery effects may be GPU intensive. BIOPAC markers are available in the starter. Quest uses PC VR (Link or Air Link), not a standalone APK.

## Licensing

Code is licensed under GPL-3.0 (see [LICENSE](../LICENSE)). Before redistribution, verify compatibility with the separately licensed proprietary Vizard runtime, including any required linking exception. Authors retain copyright; publication requires their informed agreement. Third-party assets have separate licenses and require redistribution rights. Do not upload participant data, license keys or proprietary SDK files.

Research prototypes, not clinically validated interventions.

The project is funded from the state budget by the Minister of Science and Higher Education under the Science for Society Development programme.
