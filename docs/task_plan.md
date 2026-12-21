# CS-117 lab final: task plan

Objective: a small fictional campus computer lab help desk, with no external dependencies. The rubric is 10 marks and the lab is designed for three hours.

| Task | Requirement | Full-mark approach | Deliverable / check |
|---|---|---|---|
| 1 — Web (1.5) | One-page help desk, stylesheet or image, local HTTP server, browser 200 and intentional 404 | Clear reporting instructions and fictional example; external CSS; trigger missing resource only on demand; record both real Network requests | `index.html`, `style.css`, `evidence/network_*.png` |
| 2 — Data (2) | Clean CSV, document decisions, SQLite import, three queries | Preserve starter CSV, normalize spaces and capitalization, use complete D203 row to resolve duplicate/missing status, enforce unique IDs; ask about repairs, status counts, spare devices | `devices_raw.csv`, `devices_clean.csv`, `devices.db`, `queries.sql`, query output |
| 3 — Python (2) | Ask file count, individual MB sizes, GB capacity, Mbps speed; loop, if, validation, totals and time; original feature, predicted and actual tests | Simple input loops and positive-number checks; sum sizes; use specified formulas; warn if remaining capacity is below 10%; test valid, invalid, exact fit and insufficient storage | `backup_estimator.py`, test predictions/results |
| 4 — Git (1.5) | README, ignore file, at least three commits, feature branch, PR, classmate comment, merge | Commit web, data and base estimator separately; add warning on feature branch, then push both and review before merging | Actual local Git history in bundle; online steps pending |
| 5 — Cloud/VM (1) | Local/cloud/VM division, service models, view-only share and revoke, three risks | Keep working database local, use approved SaaS for backup, Linux guest in local VM, restricted share to one classmate then revoke, specific mitigations | `report.md`, share procedure; actual share/revoke pending |
| Viva (2) | Explain and modify work independently | Practice executing each component, explain formulas, SQL and networking, change warning threshold | `docs/viva.md` |

Optional: diagnose network connection, host IP, server and HTTP status in that order.

Design decisions: plain HTML/CSS with a short JavaScript fetch solely for the deliberate 404, SQLite and standard-library Python. No real credentials, student records, external services or complex frameworks. The starter names are fictional as specified in the lab.

## Execution status

The local HTTP requests, SQLite import/queries and all five Python tests passed. Browser Network screenshots are pending because localhost was blocked by the preparation browser policy. Git commits and the feature branch exist locally; GitHub publication, an authentic classmate comment and merging are pending. Approved cloud sharing/revocation and independent viva are also pending.
