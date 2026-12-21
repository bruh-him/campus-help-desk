# Demonstration and viva — 2 marks

## Demonstrate in this order
1. Start `python -m http.server 8000` from the project directory; open localhost:8000. Show the title, stylesheet and reporting instructions. Open F12 → Network, disable cache, reload, then click the 404 test button. Explain both responses.
2. Compare raw and clean CSV files. Open `devices.db` in DB Browser and show the `devices` table, six records and primary key. Run each query and explain the results.
3. Run `python backup_estimator.py`, enter 3 files of 100, 200 and 300 MB, storage 1 GB, speed 20 Mbps. Then run the invalid or low-space case.
4. Show actual GitHub commit history, feature branch, PR, classmate comment and merged status after completing the online steps.
5. Explain the local/cloud/VM choices and show actual view-only and revoked access (or explain why approved storage was unavailable).

## Likely questions and answers

| Question | Answer |
|---|---|
| What is localhost? | The computer from which the browser is accessing the server; it is not another PC's address. |
| What is port 8000? | The listening port of the Python HTTP server. |
| What is HTTP 200 vs 404? | 200 means successful response; 404 means the server responded but cannot find that resource. |
| Why external CSS? | Keeps presentation separate from HTML structure and creates another HTTP request. |
| Does the website submit tickets? | No. It is a static page with reporting instructions; the only JS request is for the intentional missing file. |
| Why keep both CSVs? | The raw file preserves original errors; the clean file is the reliable source for import. |
| Why D203 is Repair? | Its complete matching row says Repair; the duplicate has the same ID, normalized type and location. |
| What is a primary key? | A unique identifier for each row; it prevents duplicate IDs. |
| What does WHERE do? | Filters individual records by a condition. |
| What does GROUP BY do? | Groups rows by status so COUNT(*) counts each group. |
| Why use a loop? | File sizes differ, and the number of files is determined at runtime. |
| Why int and float? | File count must be a whole number; size, storage and speed may be fractional. |
| What does try/except do? | Invalid numeric conversions do not crash the program; it asks again. |
| Why reject speed 0? | It is not a valid transfer rate and would cause division by zero. |
| Why multiply by 8? | MB contains bytes and Mbps measures bits per second; 8 bits per byte. |
| Why multiply GB by 1024? | The lab specifically defines 1 GB as 1024 MB. |
| When does the warning trigger? | Only when the backup fits and the remaining percentage is strictly below 10%. |
| Why can the exact fit still warn? | It fits mathematically but leaves 0 MB free. |
| Commit vs branch vs PR? | Commit saves a version; branch allows independent work; PR proposes merging that work for review. |
| What is SaaS? | A finished hosted application, e.g., approved cloud storage. |
| What is IaaS? | Provider-hosted virtual compute, storage and networking; a hosted VM is an example. |
| What is PaaS? | Managed application platform; the user deploys an application without managing the underlying infrastructure. |
| Why use a local VM? | To experiment in an isolated guest OS and restore snapshots. |

## Practice live changes
- Change the warning threshold: edit `LOW_SPACE_PERCENT = 10` to 15 in `backup_estimator.py`, then rerun with 900 MB, 1 GB, 20 Mbps (124 MB left = 12.11%; now warns).
- Change the SQL repair filter to `'Active'` and predict D201, D202 and D204.
- Add a fictional unique record to `devices_clean.csv` and run `python build_database.py` to rebuild the demo table. Restore the original CSV/database afterward.
- Change the heading in `index.html` and refresh the browser.
- Do not memorize blindly; run each case and explain why it works.
