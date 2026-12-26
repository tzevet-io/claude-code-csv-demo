---
name: csv-report-check
description: Use when checking the CSV task-status report demo in this project. Runs its tests and confirms the report does not change the input file.
---

# CSV report check

Check only. Do not edit any file.

1. Work in the project folder that contains `report.py`.
2. Run `python -B -m unittest -v`.
3. Take a SHA256 hash of `tasks.csv`.
   PowerShell: `Get-FileHash tasks.csv -Algorithm SHA256`
4. Run `python -B report.py tasks.csv`.
5. Hash `tasks.csv` again and compare.
6. Report: tests passed and failed, the printed report, both hashes, and
   anything you did not run.

Safety: use fictional data only. No network, no installs, no secrets. If a
step fails, stop and show the output. Do not fix it without being asked.
