# Student submissions – instructor review

[Polska wersja](../pl/kontrola_pr.md)

## GitHub configuration
In [branch settings](https://github.com/gpVRLABippas/XR-LivingLab-OpenVR/settings/branches) or Rulesets protect `main`: require pull requests and the `student-scope` status for student submissions, block force pushes and branch deletion. Configure appropriate instructor privileges for administrative changes; do not allow students to bypass rules. The check rejects PRs from branches of the upstream repository itself; administrative changes require a deliberate instructor route. The status may become selectable only after the workflow has run.

## Verification
Before accepting student projects, use a test fork to verify:
- [ ] A PR changing only `experiences/students/<own-login>/` passes.
- [ ] A PR changing a file outside that directory or renaming a file from another directory fails.
- [ ] A missing or stale check prevents student PR merges.

## Acceptance
The path check neither executes nor verifies the safety of student code. Review Files changed, the latest commit, asset rights and documentation, and test on an isolated workstation without secrets or participant data. Do not merge without a passing check and instructor review.
