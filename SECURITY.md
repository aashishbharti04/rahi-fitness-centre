# Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| 1.x     | :white_check_mark: |

## Reporting a Vulnerability

We take security seriously. If you discover a vulnerability, please **do not** open a
public GitHub issue.

Instead, email **aashish@marketdoctorsonline.com** with:

- A description of the vulnerability and its impact
- Steps to reproduce (proof-of-concept if possible)
- Any suggested remediation

You can expect an acknowledgement within **72 hours** and a status update within
**7 days**. Once the issue is resolved, we are happy to credit you (with your permission).

## Security Practices in This Project

This codebase follows several security best practices:

- **No hardcoded secrets** — all credentials are read from environment variables / `.env`,
  and `.env` is git-ignored.
- **Parameterised queries** — every database call uses bound parameters, preventing SQL
  injection.
- **Password hashing** — passwords are stored as salted PBKDF2‑HMAC‑SHA256 digests, never
  in plaintext.
- **Constant-time verification** — password checks use `hmac.compare_digest` to resist
  timing attacks.
- **Input validation** — user input is validated and sanitised before use.
- **Least privilege** — the MySQL user only needs DML/DDL on its own database.

## Hardening Recommendations for Operators

- Create a dedicated, least-privilege MySQL user instead of `root`.
- Keep your `.env` file out of version control (already enforced by `.gitignore`).
- Run on a supported, patched Python version (3.9+).
- Restrict file-system permissions on the SQLite database file.
