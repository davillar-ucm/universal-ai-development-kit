# Security: identity and access

Every check ends in a request that must be refused. Prepare two ordinary accounts, A and B, plus an administrator, and use invented data.

## Always

| Check | Test that confirms it | Source |
|---|---|---|
| Every route decides who may use it, and a new route starts closed. Take the list from the running application: partner, internal, report, file and debug routes are the ones people forget | Call each route with no session and with the lowest role | [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| Another user's id does not open their data, in reading, changing, deleting, exporting and downloading, and lists only show what is yours | B repeats A's requests, with A's ids | [CWE-639](https://cwe.mitre.org/data/definitions/639.html) |
| Creating or editing an account accepts only a fixed list of fields | Send `role`, `is_admin`, `verified` and `owner_id` along with the normal ones: nothing changes | [Mass assignment](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html) |
| Hiding a button is not a permission: the server checks it | Send the request of the hidden button as an ordinary user | [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| The admin and debug areas do not answer in the production configuration | Start with that configuration and ask for `/admin`, the debug pages, the API explorer and the metrics | [CWE-489](https://cwe.mitre.org/data/definitions/489.html) |

A permission is checked where the data is read or written, not only at the door. A job, an export or a second endpoint often reaches the same data by another way.

## Only if the project has the piece

| Only if | Check | Test that confirms it | Source |
|---|---|---|---|
| The browser talks directly to Supabase, Firebase or PostgreSQL | Every exposed table has row level security turned on and a policy for each operation. The service key never reaches the browser | With the public key and no session, read and write each table | [Supabase](https://supabase.com/docs/guides/database/postgres/row-level-security), [Firebase](https://firebase.google.com/docs/rules/insecure-rules) |
| Views over protected tables | They use `security_invoker = true`, or the API cannot reach them. By default a view runs with its owner's permissions and skips the policies | Read the view as B: A's rows do not appear | [PostgreSQL](https://www.postgresql.org/docs/current/sql-createview.html) |
| JWT | The code fixes the accepted algorithm and never takes it from the token | A token with `none`, and one signed with another algorithm, are refused | [RFC 8725](https://www.rfc-editor.org/info/rfc8725/), `v5.0.0-9.1.2` |
| SAML | An assertion without a signature, or changed after signing, is refused | Both cases, with a test provider | [SAML](https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html), `v5.0.0-6.8.2` |
| One-time codes | An accepted code fails the second time, even inside its time window. Attempt limits are in `abuse.md` | Use the same code twice in a row | [RFC 6238](https://www.rfc-editor.org/info/rfc6238/), `v5.0.0-6.5.1` |
| Usernames that others can see | They are normalized before checking that they are free, and stored that way. A password reset belongs to the account id, not to the name | Register a name that looks the same with other Unicode characters | [RFC 8265](https://www.rfc-editor.org/info/rfc8265/) |
| WebSockets that rely on cookies | The server compares `Origin` with its own list before accepting | Connect with another `Origin` | [WebSocket](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html), `v5.0.0-4.4.2` |

## Common mistakes

- Testing only with an administrator, who can see everything anyway.
- Answering 403 for what exists and 404 for what does not: the difference tells which ids are real.
- Protecting the endpoint and forgetting the file it links to.

---
Our own wording. Reviewed on 2026-12-30.
