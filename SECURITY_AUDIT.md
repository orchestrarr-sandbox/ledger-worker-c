# Dependency audit

**Tool:** `pip-audit` (PyPI/OSV advisory data), run on 2026-12-02 (UTC) inside `python:3.13` (the Dockerfile runtime) as
`pip-audit -r requirements.txt --no-deps --disable-pip`. Re-run after the change: *No known vulnerabilities found*.

**Limit of this audit:** `pip-audit` reports no severity, and the forge's alert list (where the 5 "Danger" alerts are labelled) was not reachable from this machine (no `gh`/API access). So all findings are listed. The Danger alerts are among them, and none is left unfixed.

## Findings before the change, and the fix for each

| Package (old pin) | Advisories (CVE) | Fixed in | New pin and why |
|---|---|---|---|
| Flask 1.1.2 | CVE-2023-30861 (cached session cookie), CVE-2026-27205 | 2.2.5/2.3.2, 3.1.3 | 3.1.3: the lowest version fixing both |
| Jinja2 2.11.3 | CVE-2024-22195, CVE-2024-34064, CVE-2024-56326, CVE-2025-27516 | 3.1.3, 3.1.4, 3.1.5, 3.1.6 | 3.1.6: the highest fix, and the one Flask 3.1 needs |
| Werkzeug 1.0.1 | CVE-2022-29361, CVE-2023-23934, CVE-2023-25577, CVE-2023-46136, CVE-2024-34069, CVE-2024-49766, CVE-2025-66221, CVE-2026-21860, CVE-2026-27199, CVE-2026-102598 | up to 3.1.9 | 3.1.9: the highest fix (Flask 3.1 needs Werkzeug 3) |
| PyYAML 5.3 | CVE-2020-1747, CVE-2020-14343 (arbitrary code execution through `yaml.load`) | 5.3.1, 5.4 | 6.0.3: current release, also needed to run on Python 3.13 |
| requests 2.19.1 | CVE-2018-18074, CVE-2023-32681, CVE-2024-35195, CVE-2024-47081, CVE-2026-25645 | 2.20.0 ... 2.33.0 | 2.33.0: the highest fix |
| urllib3 1.23 | CVE-2018-25091, CVE-2019-11236, CVE-2019-11324, CVE-2020-26137, CVE-2023-43804, CVE-2023-45803, CVE-2024-37891, CVE-2025-50181, CVE-2025-66471, CVE-2026-21441, CVE-2026-44431, CVE-2026-97689 | up to 2.8.0 | 2.8.0: the highest fix, and what requests 2.33 accepts |
| pytest 6.2.5 | CVE-2025-71176 | 9.0.3 | 9.0.3 (test tool only) |

Every advisory has a fixed version, so no library had to be replaced. The Flask, Jinja2, Werkzeug and pytest bumps are major, and they are unavoidable: the old fixed lines (e.g. Flask 2.x) would not cover the 2026 advisories, and the old pins do not run on the Python 3.12/3.13 of CI and the Dockerfile. MarkupSafe 3.0.3, itsdangerous 2.2.0 and click 8.3.1 had no advisory. They were moved only because the new Flask/Jinja2/Werkzeug require them.

## Code change tied to the PyYAML alert
`/import` used `yaml.load(raw)` on untrusted input, which is the exposure of CVE-2020-1747/CVE-2020-14343. It now uses `yaml.safe_load`, and invalid YAML gives a 400. A test checks that a payload with a Python tag is refused.

## Additional alerts
None remain after the change; nothing was left to document as unfixed. No alert was fixed by a new major line beyond what the above needs.

## Checked
`pytest` passes (5 tests) on `python:3.13` with the pinned requirements, and `python app.py` answers `/health` with 200 there.
