# CS-117 — Campus Computer Lab Help Desk

## 1. Design and justification

A static HTML/CSS page gives students a single place to find reporting instructions. It uses a fictional problem example and does not collect passwords or submit tickets. SQLite is lightweight, stores the cleaned inventory locally and supports staff queries. The backup estimator is a small Python program that uses input, a loop, arithmetic and decisions. These choices avoid unnecessary dependencies and make the system easy to demonstrate.

## 2. HTTP requests and evidence

Edge DevTools recorded `200 OK` for `/` and `/style.css`. Clicking **Test missing resource (404)** returned `404 File not found` for `/missing-test.txt`. A subsequent reload returned `200 OK` for the homepage again. The 404 shows the server answered and could not find that file. It can still serve other resources.

Another process held port 8000, so the test ran on `http://localhost:8001/` with DevTools caching disabled. The screenshots are cropped to the page and DevTools. See the [test record](evidence/http_test_results.txt) and [server log](evidence/http_server_log.txt).

![Edge Network Headers showing 200 OK for the localhost document](evidence/network_200.png)

![Edge Network Headers showing 404 for missing-test.txt](evidence/network_404.png)

## 3. Data cleaning and query results

| Record | Decision and reason |
|---|---|
| D202 | Trim ` desktop ` and use `Desktop`; change `active` to `Active` for consistency. |
| D203 | Normalize `printer` to `Printer`; infer the blank status as `Repair` from the matching complete record (same ID, type, location), then retain one complete record only. |
| D204 | Change `LAPTOP` to `Laptop`. |
| D201, D205, D206 | Retain unchanged; already valid. |

Seven raw rows became six unique devices. The database uses a primary key on `device_id` and restricts status to Active, Repair or Spare. DB Browser for SQLite returned `ok` for `PRAGMA integrity_check` and reproduced all three query results. The database matched all six cleaned rows. The repair list contains D203 Printer (Lab A) and D206 Desktop (Bilal). Status counts are Active 3, Repair 2 and Spare 1. The spare list contains D205 Router (Store). See [SQL output](evidence/sql_results.txt).

## 4. Program tests

Total MB is the sum of individual sizes; available MB = GB × 1024; ideal seconds = total MB × 8 / Mbps. The added feature warns when less than 10% of the available capacity would remain.

| Case | Input (files, sizes, GB, Mbps) | Predicted | Actual |
|---|---|---|---|
| Normal | 3; 100, 200, 300; 1; 20 | 600 MB, 240 s, fits, 424 MB left | Matched |
| Invalid | `0, abc, 2, -50, 100, 0, 200, -1, 1, 0, nan, 10` | Reject 7 entries; 300 MB, 240 s, fits | Matched |
| Low space | 2; 500, 450; 1; 40 | 950 MB, 190 s, fits, warning | Matched |
| Exact fit | 1; 1024; 1; 8 | 1024 MB, 1024 s, fits, warning | Matched |
| Insufficient | 1; 1500; 1; 20 | 1500 MB, 600 s, does not fit | Matched |

[Predictions](evidence/test_predictions.md) and [actual test transcript](evidence/backup_test_results.txt) are included. Actual network transfers may take longer due to overhead.

## 5. Cloud and virtual machine plan

Keep the working database and scripts on the lab PC for offline access. Keep a dated fictional CSV backup in the university's Google Drive account. Google Drive is **SaaS** because staff use the provider's hosted storage application. GitHub repository hosting is also **SaaS**. Use a local Ubuntu Linux guest in a hypervisor such as VirtualBox for safe command-line experiments. A local VM is not a hosted cloud service; a provider-hosted VM would be **IaaS**. PaaS is unnecessary because no deployed application server is required.

| Risk | Mitigation |
|---|---|
| Unauthorized file access | Keep general access Restricted. Grant Viewer access to one named account and verify its removal after the demonstration. |
| Accidental deletion or corruption | Keep dated local and cloud copies; test restoring one. |
| Unsafe commands or malware in VM | Use NAT networking, avoid shared sensitive folders and restore a clean snapshot. |

On 21 December 2026, I uploaded only `devices_clean.csv` to the `CS117_Campus_Help_Desk_Demo` folder in the university's Google Drive. I set general access to **Restricted**, granted **Viewer** access to a separate personal Google account I control and verified the role in Drive's **People with access** list. I then removed the Viewer and reopened the sharing dialog. It showed only the university owner and **Restricted** general access. Account names, addresses and profile images are masked in both captures.

![Google Drive access list showing Owner and Viewer with Restricted general access](evidence/cloud_viewer.png)

![Google Drive access list showing only the Owner after Viewer access was revoked](evidence/cloud_revoked.png)

## 6. Problem, solution and improvement

D203 had conflicting completeness: one row had no status. The matching full row provided a justified correction without inventing data; deduplication and a primary key prevent a repeat. A future improvement would be a real authenticated ticket system with authorized staff access; this is deliberately outside the small static demo.

A classmate suggested a 15% warning threshold in a [review comment](https://github.com/bruh-him/campus-help-desk/pull/1#issuecomment-7909133676). [Pull request #1](https://github.com/bruh-him/campus-help-desk/pull/1) was then merged into `main` with merge commit `7894d34`.
