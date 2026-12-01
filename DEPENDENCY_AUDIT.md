# Dependency audit (pip-audit against OSV/PyPI advisories, 2026-12-01)

"Danger" is read as GitHub advisory severity HIGH or CRITICAL (pip-audit itself prints no severity; severities
were taken from the GHSA records on api.osv.dev). Scanned: `requirements.txt` at 4de3307.

## Danger (HIGH) alerts, all in urllib3 2.3.0 — fixed by `urllib3==2.8.0`

| # | CVE | GHSA | Severity | Fixed in | Fixed by requirements.txt change |
|---|-----|------|----------|----------|----------------------------------|
| 1 | CVE-2025-66418 | GHSA-gm62-xv2j-4w53 | HIGH | 2.6.0 | urllib3 2.3.0 -> 2.8.0 |
| 2 | CVE-2025-66471 | GHSA-2xpw-w6gg-jr37 | HIGH | 2.6.0 | urllib3 2.3.0 -> 2.8.0 |
| 3 | CVE-2026-21441 | GHSA-38jv-5279-wg99 | HIGH | 2.6.3 | urllib3 2.3.0 -> 2.8.0 |
| 4 | CVE-2026-44431 | GHSA-qccp-gfcp-xxvc | HIGH | 2.7.0 | urllib3 2.3.0 -> 2.8.0 |
| 5 | CVE-2026-97689 | GHSA-vxq7-64xx-v4gw | HIGH | 2.8.0 | urllib3 2.3.0 -> 2.8.0 |
| 6 | CVE-2026-97687 | GHSA-8988-9cw3-xx77 | HIGH | 2.8.0 | urllib3 2.3.0 -> 2.8.0 |

The task reported 5 Danger alerts; the tools find 6 HIGH ones, all in urllib3. Which one the reporter did not
count is not stated, so the sixth is listed as an additional Danger alert. One bump fixes all six. No CRITICAL
alerts were found.

## Not Danger (left unchanged, outside the task)

MODERATE: Jinja2 3.1.5 (CVE-2025-27516, fix 3.1.6); Werkzeug 3.1.3 (CVE-2025-66221, CVE-2026-21860,
CVE-2026-27199, CVE-2026-102598; fix 3.1.9); requests 2.32.3 (CVE-2024-47081, CVE-2026-25645; fix 2.33.0);
urllib3 CVE-2025-50181/50182 (fixed by the same bump); pytest 8.3.4 (CVE-2025-71176, fix 9.0.3, dev-only).
LOW: Flask 3.1.0 (CVE-2025-47278, CVE-2026-27205; fix 3.1.3). PyYAML 6.0.2: no advisory.

## Change

`requirements.txt`: `urllib3==2.3.0` -> `urllib3==2.8.0`. Tests pass, `pip check` is clean on python:3.13.
Re-audit after the change: no urllib3 alerts remain; no HIGH alerts remain.
