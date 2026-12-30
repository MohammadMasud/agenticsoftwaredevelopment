---
name: defensive-review
description: Review code and configuration in an assigned scope for security weaknesses - authentication, authorization, input handling, secrets, data exposure, dependencies and configuration - and report each finding with location, impact, severity and a concrete fix. Source review and ordinary tests only; no attacks against live systems.
---

# Defensive security review

Find the ways this code could be misused, and say exactly how to close them. Work from the source, configuration and ordinary tests. Never attack live or shared systems, run exploit tooling against real targets, or handle real credentials or personal data. If a check would need that, describe the test instead.

## 1. Map the attack surface

Before reading line by line, list:

- **Entry points:** HTTP routes, GraphQL resolvers, message consumers, scheduled jobs, CLI commands, webhooks, file uploads, admin tools.
- **Trust boundaries:** where data from users, other services, files, URLs or the database crosses into code that trusts it.
- **Assets:** personal data, payment data, credentials and tokens, admin abilities, money-moving actions.
- **Identity:** how users are authenticated, how sessions or tokens are issued, checked and revoked, and where authorization decisions are made.

## 2. Check each area

| Area | Look for |
|---|---|
| **Authorization** (most common serious bug) | every route and action checks the caller's permission *on that specific object* (IDOR: `/orders/123` readable by any logged-in user); admin functions reachable by normal users; checks done in the UI only; mass assignment (`role`, `owner_id` accepted from the request body) |
| **Authentication and sessions** | password storage (bcrypt, scrypt or Argon2 only), brute-force protection, session fixation, token expiry and revocation, JWT `alg` and signature checking, password reset tokens (single use, expiring, unguessable), MFA bypass paths |
| **Injection** | SQL or NoSQL built with string concatenation, shell commands with user input, template injection, LDAP and XPath, unsafe deserialization (`pickle`, Java serialization, `yaml.load`) |
| **Output and browser** | XSS (raw HTML rendering, `dangerouslySetInnerHTML`, `v-html`, unescaped templates), CSRF protection on state-changing requests, CORS (no wildcard with credentials), security headers (CSP, HSTS, frame-ancestors), open redirects |
| **Server-side requests and files** | SSRF (fetching user-supplied URLs; cloud metadata at 169.254.169.254), path traversal (`../` in file names), upload type and size limits, archive extraction (zip slip), files served with the right content type |
| **Secrets** | hardcoded keys or passwords, secrets in logs, error messages, URLs, client bundles or committed `.env` files; secrets in container images or CI logs |
| **Data exposure** | API responses returning more fields than the UI shows (password hashes, emails, internal IDs), verbose errors and stack traces, personal data in logs or analytics, missing encryption for sensitive fields |
| **Business logic** | negative quantities or prices, skipping steps of a flow, replaying requests, race conditions on balances or inventory, limits enforced only client-side |
| **Dependencies** | known-vulnerable versions (run the ecosystem's audit: `npm audit`, `pip-audit`, `mvn dependency-check`, `govulncheck`, `bundle audit`), unmaintained packages, unpinned versions, install scripts |
| **Configuration and infrastructure** | debug mode on, default credentials, permissive IAM roles or bucket policies, public storage, containers running as root, missing TLS, overly open network rules |
| **Crypto** | home-made crypto, ECB mode, MD5 or SHA-1 for security, `Math.random()` for tokens, static IVs, disabled certificate validation |

Prioritize code on the attack surface you mapped and code touched by the change under review.

## 3. Rate each finding

| Severity | Meaning |
|---|---|
| **Critical** | remote, unauthenticated or trivial exploitation leading to data breach, account takeover or code execution |
| **High** | serious impact but needs an account, a specific role or a precondition |
| **Medium** | limited impact or hard to exploit; defence-in-depth gaps on sensitive paths |
| **Low** | best-practice gaps with little direct impact |

Mark each finding **confirmed** (you traced input to sink, or a test demonstrates it) or **suspected** (pattern looks unsafe; flow not fully traced). Don't inflate: a theoretical issue on an internal-only path is not Critical.

## Report

```
Scope: <paths, revision>    Attack surface: <entry points reviewed>
Summary: <n> critical, <n> high, <n> medium, <n> low

### <n>. <title>  [severity, confirmed | suspected]
Location: path:line
Issue: what is wrong, and the input → sink path
Impact: what an attacker could do, and who they need to be
Fix: the specific change (code-level), plus defence in depth if relevant
Test: a regression test that asserts the protection (e.g. "user B gets 404 on user A's order")

Not reviewed: <areas out of scope or not reached>
```

Keep evidence free of real secrets and personal data. Report any real secret found in code immediately as Critical, with "rotate it" as part of the fix: removing it from the code alone doesn't help.
