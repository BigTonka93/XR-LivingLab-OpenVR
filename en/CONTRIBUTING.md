[Polska wersja](../pl/ZASADY_WSPOLPRACY.md)

# Individual student projects

1. Fork the repository to your personal GitHub account, clone your fork and create a project branch.
2. Create exactly one personal directory: `experiences/students/<github-login>` (lowercase login, matching your GitHub account; `pl` and `en` are reserved for documentation, contact the instructor in case of conflict). Copy the [starter](../template/en/README.md) or an [example](README.md#getting-started) into it. Never modify files outside your directory.
3. Rename the entry script to `main.py`. Include separate `en/README.md`, `pl/INSTRUKCJA.md`, `en/ASSETS_LICENSE.md` and `pl/LICENCJE_ZASOBOW.md` files and legally acquired assets. Use the [experience template](../docs/en/experience_readme_template.md) and [asset register](../docs/en/assets_license_template.md).
4. Open one draft pull request from your fork's project branch to the upstream main branch. Check Files changed: every changed path, including any rename source, must be inside your directory. A pull request targets a branch, not a folder.
5. Every week commit and push progress to the same branch. Update the same pull request with a short summary, test results and next steps. Sync with upstream as needed without editing shared files.
6. Build a roughly five-minute art-based experience. Support desktop without headset, startup choice for PC VR, relative paths, safe stop/restart and optional markers. BIOPAC must not be required.
7. Follow the [four-session plan](../docs/en/student_workflow.md) and [acceptance tests](../docs/en/vizard_resources.md). After the final test, mark the pull request ready for review.
8. The technical review checks the changed paths and repository integrity. The instructor evaluates the running experience, psychological design and documentation and decides whether to merge. Never merge your own submission. A passing path check is not functional or clinical validation.

## Authors and rights

Authors retain copyright. Public release requires informed agreement from all authors and the right to license contributed code under GPL-3.0. Agree on a non-public assessment alternative with the instructor if needed.

Own art may be licensed CC BY-SA 4.0 and documentation CC BY 4.0 with explicit notices. Third-party assets require redistribution permission. No identifiable participant data, proprietary SDK files or license keys may be uploaded. Verify Vizard license compatibility before publication.
