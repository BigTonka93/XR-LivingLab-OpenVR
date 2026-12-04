[Polska wersja](CONTRIBUTING.pl.md)

# Contribution rules

1. Fork the repository and create a branch for your team.
2. Copy [Art Portal](examples/art_portal/README.md), [Leaves on a Stream](examples/leaves_on_stream/README.md) or the [minimal starter](template/README.md) into `experiences/<team-name>`. Keep the original examples unchanged.
3. Rename the entry script to `main.py`. Include separate English and Polish documentation files: `README.md`, `README.pl.md`, `ASSETS_LICENSE.md`, `ASSETS_LICENSE.pl.md`, and the necessary legally acquired assets. Use the [experience template](docs/experience_readme_template.md) and [asset register](docs/assets_license_template.md).
4. Design an approximately five-minute art-based microexperience. Explain its psychological mechanism, artistic component and hypothesis.
5. Provide desktop mode without a headset, a startup choice for PC VR, relative paths, a stop/restart procedure and optional markers. BIOPAC must not be required.
6. Run the [acceptance tests](docs/vizard_resources.md). Report PASS, FAIL or NOT TESTED separately for desktop, VR and BIOPAC.
7. Open a pull request using the [English template](.github/pull_request_template.md) or copy the [Polish template](.github/PULL_REQUEST_TEMPLATE/polish.md). The instructor reviews code, documentation and rights.

## Authors and rights

Authors retain copyright. Public release requires informed agreement from all authors and the right to license contributed code under GPL-3.0. Agree on a non-public assessment alternative with the instructor if needed.

Own art may be licensed CC BY-SA 4.0 and documentation CC BY 4.0 with explicit notices. Third-party assets require redistribution permission. No identifiable participant data, proprietary SDK files or license keys may be uploaded. Verify Vizard license compatibility before publication.
