# Security: secrets

Never print a secret's value: not in the chat, a report, a test or a commit. Name the file, the line and the kind of secret.

## Always

| Check | How | Source |
|---|---|---|
| No secret in the files or in the Git history | `betterleaks git .` if the developer agrees to install it. Without it, list the names first: `git log --all --diff-filter=A --name-only --format= -- "*.env*" "*.pem" "*.key" "*credentials*"`, and then search the history for the prefixes of the providers that the project uses | [Secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| No secret in what reaches the user | Build for production and search the output, not the source. Variables that start with `NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_` or `REACT_APP_` end up in the browser or in the app | The framework's page on environment variables |
| The application refuses to start when a required secret is missing | Start it without the variable. A default value such as `changeme` is a finding | [CWE-1188](https://cwe.mitre.org/data/definitions/1188.html) |
| `.env.example` has the names and no real values | Compare the names with what the code reads | |

The output of a secret scanner contains the secrets. Keep it out of the repository and of the report.

With many results, [TruffleHog](https://github.com/trufflesecurity/trufflehog) says which ones still work: `trufflehog git file://. --results=verified --no-update`. To find out, it signs in to each provider with the secret, so ask first. Use it to decide the order, not to rule anything out: it does not recognize the secrets of your own services.

**If one has leaked,** the order matters:

1. The developer revokes it at the provider and creates another one. This is the fix: copies and clones of the old history still exist.
2. They check in the provider's log whether somebody used it.
3. Cleaning the history comes last and is optional. It changes every commit and affects everyone with a clone, so ask first. See [GitHub's guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## Only if the project has the piece

| Only if | Check | Test that confirms it | Source |
|---|---|---|---|
| Session tokens, reset links, invitations or public links | They come from the cryptographic generator of the language, with at least 128 bits. `Math.random`, `random` and the current time do not qualify, and ASVS says that a UUID falls short | Follow the token back to the function that creates it | `v5.0.0-11.5.1` |
| Code that compares tokens, signatures or keys | It uses the constant-time function of the language, not `==` | Read where it compares | [Node](https://nodejs.org/api/crypto.html), `v5.0.0-11.2.4` |
| Sign-in or password recovery | The answer is the same, and takes about the same time, whether or not the account exists | Time twenty attempts with an address that exists and twenty with one that does not | [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) |
| Encryption written in the project | An authenticated mode such as GCM, a new nonce for each message, and one single error for any failure to decrypt | Change one byte of the encrypted text: it is refused, with the same message as any other failure | [Cryptographic storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html), `v5.0.0-11.3.3` |

---
Our own wording. [Betterleaks](https://github.com/betterleaks/betterleaks) is MIT and TruffleHog AGPL-3.0. Reviewed on 2026-12-30.
