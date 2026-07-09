# CodeAlpha Task 3 - Secure Coding Review

## Overview
For this task I wrote a small Flask application on purpose (`vulnerable_app/app.py`)
containing a handful of common, realistic security mistakes, then reviewed
it manually as if it were someone else's code submitted for audit. The full
write-up is in `Secure_Code_Review_Report.docx`.

## Why write the vulnerable app myself instead of reviewing a random project?
It let me control the scope tightly enough to review every line, while still
covering several major vulnerability classes (SQL injection, XSS, insecure
credential storage, hardcoded secrets, unsafe runtime config) in a single
small file — good for demonstrating the review process end to end rather
than skimming a huge codebase.

## Files
- `vulnerable_app/app.py` — the sample application under review (a tiny
  login + search portal). **Not meant to be deployed anywhere** — it's
  intentionally insecure for the purpose of this exercise.
- `Secure_Code_Review_Report.docx` — the full review report: methodology,
  a findings summary table, six detailed findings (each with the vulnerable
  code, severity, and a concrete fix), and general recommendations.

## Findings at a glance
| # | Issue | Severity |
|---|-------|----------|
| 1 | SQL Injection - login form | Critical |
| 2 | SQL Injection - search endpoint | Critical |
| 3 | Reflected XSS via unsanitized template string | High |
| 4 | Plaintext password storage | High |
| 5 | Hardcoded secret key | Medium |
| 6 | Debug mode enabled / bound to 0.0.0.0 | Medium |

Full descriptions and remediation steps are in the report.

## Tools / Method
Manual line-by-line review, tracing user input from each Flask route
through to where it's used (database queries, templates, config). No
automated scanner was used for this pass, though the report notes Bandit
or Semgrep as reasonable next steps for larger codebases.
