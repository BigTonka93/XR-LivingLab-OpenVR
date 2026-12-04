[Polska wersja](../pl/ZASADY_WSPOLPRACY.md)

# Individual student projects

1. Read the publication rules below before creating a public fork. Fork the repository to your personal GitHub account, clone your fork and create a project branch.
2. Create exactly one personal directory: `experiences/students/<github-login>` (lowercase login, matching your GitHub account; `pl` and `en` are reserved for documentation, contact the instructor in case of conflict). Copy the [starter](../template/en/README.md) or an [example](README.md#getting-started) into it. Copy the selected folder contents without an extra enclosing directory. Never modify files outside your directory.
3. Rename the entry script to `main.py`. Include separate `en/README.md`, `pl/INSTRUKCJA.md`, `en/ASSETS_LICENSE.md` and `pl/LICENCJE_ZASOBOW.md` files and legally acquired assets. Use the [experience template](../docs/en/experience_readme_template.md) and [asset register](../docs/en/assets_license_template.md).
4. Open one draft pull request from your fork's project branch to the upstream main branch. Check Files changed: every changed path, including any rename source, must be inside your directory. A pull request targets a branch, not a folder.
5. Every week commit and push progress to the same branch. Update the same pull request with a short summary, test results and next steps. Sync with upstream as needed without editing shared files.
6. Build a roughly five-minute art-based experience. Support desktop without headset, startup choice for PC VR, relative paths, safe stop/restart and software support for START, END, ABORT and hypothesis-relevant event markers. OFF mode must work without hardware; BIOPAC connection and recording are optional.
7. Follow the [four-session plan](../docs/en/student_workflow.md) and [acceptance tests](../docs/en/vizard_resources.md). After the final test, mark the pull request ready for review.
8. The technical review checks the changed paths and repository integrity. The instructor evaluates the running experience, psychological design and documentation and decides whether to merge. Never merge your own submission. A passing path check is not functional or clinical validation.

## Authors and rights

Releasing your own contribution under the free GPL-3.0 license does not transfer copyright to XR Living Lab, the Institute of Psychology of the Polish Academy of Sciences, or other users. You retain the rights you hold, including the inalienable right of authorship and the choice of how your work is credited under Article 16 of the [Polish Copyright and Related Rights Act](https://eli.gov.pl/eli/DU/2025/24/ogl).

Others may use, modify and distribute the code, including commercially, under the [GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.html). Distribution requires preserving the applicable copyright and license notices; distributed modified versions must identify changes and their dates and remain under GPL-3.0 to the extent required by the license. Do not claim authorship of someone else's contribution. We also encourage citing the project and linking to the original; the preferred citation format is not an additional GPL condition.

You may showcase your own contribution in your portfolio and CV and continue developing it after the course, respecting other authors' rights and the licenses of incorporated materials. Rights previously granted under GPL-3.0 remain effective subject to its terms.

In both documentation versions, identify the author(s) (name, pseudonym or an identifier respecting the choice of anonymity), year, title, license, original project URL and preferred citation. Add copyright and license notices to your own source code and preserve existing notices for other contributions. See the [source header example and documentation copying instructions](../docs/en/experience_readme_template.md).

A public fork, a push to a public fork and opening a pull request (including Draft) can expose files and commit metadata before merging. Before the first public push, obtain informed agreement from all authors and ensure you have the right to license contributed code under GPL-3.0. If you do not wish to publish your project or author information, arrange a non-public assessment alternative with the instructor before uploading any of your own materials to a public fork. You may configure a GitHub noreply address for commit metadata; a pseudonym in documentation alone does not guarantee anonymity.

Own art may be licensed CC BY-SA 4.0 and documentation CC BY 4.0 with explicit notices. Third-party assets require redistribution permission. No identifiable participant data, proprietary SDK files or license keys may be uploaded. Verify Vizard license compatibility before publication.
