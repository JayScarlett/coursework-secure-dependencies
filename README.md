# Secure dependencies in CI pipelines

The Git history preserves three stages. Push each stage separately and wait for its Actions run before pushing the next stage. Run `git log --reverse --oneline` to obtain the commit IDs. Set `origin` to the empty public coursework repository and push each commit in order with `git push origin <commit>:refs/heads/main`.

1. The baseline uses the exact vulnerable pins from the handout. Open **Actions → CI with Security Checks → PyPA dependency audit** and show the real advisories.
2. The rubric update uses its exact requested replacement pins. Show what this resolves and any findings that remain.
3. The final update addresses advisories published after the handout. Show the audit step's actual result. A green workflow badge by itself only confirms that required steps passed, since scan steps continue on error.

The workflow follows the supplied test, Safety, and Bandit structure. Scanners run in their own environment, with a separate PyPA audit to provide a dependency scan if Safety's legacy command is unavailable. Source tests make no external network requests. The audit checks package metadata against advisory data.

For narration, Requests CVE-2018-18074 concerns HTTP redirects. Older Requests versions could retain an Authorization header when a request redirected from HTTPS to HTTP on the same host. That can expose credentials in plaintext in transit. Requests 2.20.0 fixed that CVE, so use CVE-2023-32681 for the assigned 2.20.0 baseline if it appears in the audit. It concerns leakage of proxy authorization data in certain redirects. The maintainer advisory describes affected versions and the fix.

- [Requests CVE-2023-32681 maintainer advisory](https://github.com/psf/requests/security/advisories/GHSA-j8r2-6x86-q33q)
- [urllib3 maintainer advisories](https://github.com/urllib3/urllib3/security/advisories)
- [PyPA audit documentation](https://github.com/pypa/pip-audit)

