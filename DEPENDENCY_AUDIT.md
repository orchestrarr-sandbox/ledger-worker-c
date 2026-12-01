# Dependency audit (2026-12-01)

Tool: `pip-audit -r requirements.txt --no-deps` (OSV/PyPI advisories) run in `python:3.13`. pip-audit prints no
severity, so severity was taken from the GHSA records on api.osv.dev ("Danger" = HIGH or CRITICAL).
Scanned: `requirements.txt` at 9a23996 (urllib3 2.5.0, requests 2.32.4, Werkzeug 3.1.3, Flask 3.1.1, pytest 8.3.5).

## Danger (HIGH) findings: all in urllib3 2.5.0

| # | CVE | GHSA | Severity | Fixed in | Summary |
|---|-----|------|----------|----------|---------|
| 1 | CVE-2025-66418 | GHSA-gm62-xv2j-4w53 | HIGH | 2.6.0 | unbounded number of links in the decompression chain |
| 2 | CVE-2025-66471 | GHSA-2xpw-w6gg-jr37 | HIGH | 2.6.0 | streaming API mishandles highly compressed data |
| 3 | CVE-2026-21441 | GHSA-38jv-5279-wg99 | HIGH | 2.6.3 | decompression-bomb safeguards bypassed on redirects |
| 4 | CVE-2026-44431 | GHSA-qccp-gfcp-xxvc | HIGH | 2.7.0 | sensitive headers forwarded across origins (proxied low-level API) |
| 5 | CVE-2026-97689 | GHSA-vxq7-64xx-v4gw | HIGH | 2.8.0 | `stream()`/`read_chunked()` buffers an unbounded chunk |
| 6 | CVE-2026-97687 | GHSA-8988-9cw3-xx77 | HIGH | 2.8.0 | HTTPS proxy TLS configuration may be ignored |

The task says 5 Danger alerts; the tool finds 6 HIGH ones (no CRITICAL), all in urllib3. The task does not say
which one was not counted, so all six are fixed and listed.

## Fix and minimum version

`requirements.txt`: `urllib3==2.5.0` -> `urllib3==2.8.0`. Fixes #1-#2 need >= 2.6.0, #3 >= 2.6.3, #4 >= 2.7.0,
#5-#6 >= 2.8.0. So 2.8.0 is the lowest single version that fixes all six; no lower version does. requests 2.32.4
accepts it (`urllib3<3`), and no library replacement is needed.

## Remaining after the change (not Danger, left unchanged, outside the task)

- MODERATE: Werkzeug 3.1.3 (CVE-2025-66221, CVE-2026-21860, CVE-2026-27199, CVE-2026-102598; fix 3.1.9);
  requests 2.32.4 (CVE-2026-25645, fix 2.33.0); pytest 8.3.5 (CVE-2025-71176, fix 9.0.3, dev-only).
- LOW: Flask 3.1.1 (CVE-2026-27205, fix 3.1.3).
- No HIGH or CRITICAL finding remains (see re-audit below).

## Tested

In `python:3.13` (the Dockerfile base): `pip install -r requirements.txt`, `pip check`, `pytest`, and the
re-run of pip-audit (no urllib3 finding left; 13 non-HIGH findings in 4 packages remain). The image was built and the container answers `{"status":"ok"}` on `/health`. `pip install` and `pip check` also pass on python:3.12 (the CI version).
