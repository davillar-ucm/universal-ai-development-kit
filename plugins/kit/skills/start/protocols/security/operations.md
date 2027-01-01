# Security: operation

What happens around the code once it is running.

## Checks

| Check | Test that confirms it | Source |
|---|---|---|
| Production has debug mode off, no default passwords, and a server meant for production. Only the pages that need it accept requests from other sites | Start with the production configuration and cause an error | [A02:2025](https://top10.owasp.org/2025/) |
| An error shows the user a message and a reference, and leaves the detail in the log | Cause one in each layer: no paths, queries or versions in the answer | [Error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) |
| The log has sign-ins, refusals, changes of permissions, money and admin actions, with who and when | Do one of each and find it in the log | [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) |
| The log has no passwords, tokens or unnecessary personal data | Use invented values that are easy to recognize, and search for them in every log, including those of the proxy and the error service | [CWE-532](https://cwe.mitre.org/data/definitions/532.html) |
| Dependencies are fixed by a lockfile and have no known vulnerability that this project can reach | The scanner below. For each result, say whether the affected function is used | [A03:2025](https://top10.owasp.org/2025/) |

## Backups and ransomware

A backup counts when it has been restored. Ask, or find out:

1. How much data can be lost, and how long can the service be down. Without these two answers no plan can be judged.
2. Is there a copy that the application's own credentials, and the server's, cannot change or delete? An attacker who gets in deletes the copies first.
3. When was it last restored? Offer to do it now in an empty environment, with a count of records before and after, and the time it took.
4. Does it include the files, the configuration and the keys, and not only the database?

Sources: [CISA](https://www.cisa.gov/stopransomware/ransomware-guide), [NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final).

## Checks on every push

Fixed rules, without a model. Add the ones that the project lacks, after the developer agrees:

| Covers | Tool | Command |
|---|---|---|
| Known vulnerabilities in dependencies | [OSV-Scanner](https://github.com/google/osv-scanner) | `osv-scanner scan source -r .` |
| Secrets in the files and the history | [Betterleaks](https://github.com/betterleaks/betterleaks) | `betterleaks git .` |
| Known insecure patterns | [Semgrep Community Edition](https://github.com/semgrep/semgrep) | `semgrep scan --config p/default --metrics=off` |

On GitHub, Dependabot and secret scanning may already cover the first two: look before adding another. In the workflow, fix each action to a full commit, give the job read permission only, and never print the environment. Run the tools once locally first. If the project already has findings, agree on what to do with them before the check can block anybody.

## Only if the project has the piece

| Only if | Check | Source |
|---|---|---|
| A container image | Known vulnerabilities in its base and its packages: `osv-scanner scan image <name>:<tag>` | [OSV-Scanner](https://google.github.io/osv-scanner/usage/scan-image) |
| Infrastructure files: Terraform, CloudFormation, Kubernetes, Helm, a Dockerfile | Public storage, open ports and containers that run as administrator: `trivy config --disable-telemetry --skip-version-check .` In CI, fix it to a full commit: its version tags have already been replaced with malware once | [Trivy](https://github.com/aquasecurity/trivy) |
| Its own HTTP/2 server or proxy | The installed version fixes CVE-2023-44487 and CVE-2025-8671. On managed hosting, the provider does it | [CISA](https://www.cisa.gov/news-events/alerts/2023/10/10/http2-rapid-reset-vulnerability-cve-2023-44487), [CERT/CC](https://kb.cert.org/vuls/id/767506) |
| A proxy in front of its own server | HTTP/2 from end to end, or a proxy that refuses ambiguous requests | [PortSwigger](https://portswigger.net/web-security/request-smuggling), `v5.0.0-4.2.1` |
| A CDN or a shared cache | Private pages send `Cache-Control: private, no-store`. A header that changes the page is part of the cache key or is ignored. Test: open a private page as A, and ask for the same address without a session | [PortSwigger](https://portswigger.net/web-security/web-cache-poisoning), `v5.0.0-14.2.2` |

---
Our own wording. OSV-Scanner is Apache-2.0, Betterleaks MIT and Semgrep CE LGPL-2.1, with separate terms for its rules. Trivy is Apache-2.0. Reviewed on 2026-12-30.
