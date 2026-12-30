# Security: inputs and files

Everything that arrives from outside, not only forms: headers, query strings, webhooks, imported files, messages from a queue, and data that another system wrote in your database.

## Always

| Check | Test that confirms it | Source |
|---|---|---|
| A wrong shape gets a clear refusal, not a crash or a dropped connection | For each entry: an empty body, `[]`, `null`, a number where text goes, a nested object, very old and very distant dates, zero and negative amounts | [CWE-20](https://cwe.mitre.org/data/definitions/20.html) |
| Text, lists, files and whole requests have a maximum size, and slow clients a time limit | Send one item above the limit. For the whole request, declare a length that is false or negative | [CWE-770](https://cwe.mitre.org/data/definitions/770.html) |
| Business limits are checked on the server: duration, quantity, dates in the past | Send the request without the page | |
| Text from users is shown as text | Save `<img src=x onerror="document.title='xss'">` in each field, and open every page, email and export where it appears | [XSS](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) |

Look first where a value leaves for another language: `innerHTML`, `dangerouslySetInnerHTML`, `v-html`, `| safe`, SQL built by joining text, a shell command, a file path, a spreadsheet cell.

## Only if the project has the piece

| Only if | Check | Test that confirms it | Source |
|---|---|---|---|
| Uploads | The type is decided by the content and an allowed list. The server chooses the name. Files live outside the code, or on another domain, and are never executed. SVG and HTML are downloaded, not opened | Upload a harmless script with an image's name, and an SVG with a script. Ask for both: neither runs | [File upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [CWE-434](https://cwe.mitre.org/data/definitions/434.html) |
| The server opens addresses given by users: previews, imports, webhooks | Only the allowed destinations, checked again after each redirect | Ask for `http://127.0.0.1` and for a public address that redirects there | [SSRF](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) |
| Paths or commands with text from users | The value is looked up in a list instead of being joined. Commands receive arguments as a list, without a shell | `../` in the name, and a `;` with a harmless command | [CWE-22](https://cwe.mitre.org/data/definitions/22.html), [CWE-78](https://cwe.mitre.org/data/definitions/78.html) |
| Regular expressions on users' text | The text has a maximum length before the expression runs | A long text that almost matches returns quickly | [CWE-1333](https://cwe.mitre.org/data/definitions/1333.html), `v5.0.0-1.3.12` |
| JavaScript that merges objects from users | Only known fields are accepted | `{"__proto__": {"isAdmin": true}}` changes nothing in a new object | [Prototype pollution](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html), `v5.0.0-15.3.6` |
| Templates on the server | Users' text goes in as data and is never part of the template | `{{7*7}}` comes out as written | [PortSwigger](https://portswigger.net/web-security/server-side-template-injection), `v5.0.0-1.3.7` |
| XML, which includes SVG and DOCX | The parser has document types and external entities turned off | A file with an external entity that points to a test file of yours does not show it | [XXE](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html), `v5.0.0-1.5.1` |

## Common mistakes

- Validating in the page and trusting it on the server.
- Cleaning a value when it arrives instead of escaping it where it is shown: the same text goes to a page, an email and a spreadsheet, and each one needs something different.
- Testing the main form and forgetting the import.

---
Our own wording. Reviewed on 2026-12-30.
