# Stale-claim audit — conxian-org-site (session 10 of 16)

> **Date:** 2026-12-20 | **Commit:** `f524396` | **Method:** current-facing docs vs code/config
> **Scope:** README, ARCHITECTURE, AGENTS, CLAUDE, `src/content/docs/**`, `docs/**`,
> `package.json`, `astro.config.mjs`
> **Excluded by design:** `RECONNAISSANCE_AND_ARCHITECTURE_REVIEW.md` (historical review).

## Verdicts

| # | Claim | Source | Evidence | Verdict |
|:--|:---|:---|:---|:---|
| 1 | "Astro v7" | README | `package.json` `astro ^7.4.14` | Accurate |
| 2 | Links: ARCHITECTURE, LICENSE, `.github/workflows/ci.yml`, capability-evidence page | README | All exist | Accurate |
| 3 | Domain routing table (`nexus.conxian.org`, `gateway…`, etc.) | README | Explicitly "proposed … not deployment claims" | Accurate |
| 4 | No stale ecosystem version strings (`0.4.23`, `0.1.5`, `0.3.3`, `2.1.0`, `0.2.5`) | README, ARCHITECTURE, `src/**`, `docs/**` | None found | Clean |
| 5 | `package.json` version `0.0.1` | `package.json` | Site is not a versioned release surface | Accurate |
| 6 | Security policy file | — | No `SECURITY.md`; README badge links CI | **Gap, not a stale claim** |

## Changes

No claim corrections were needed. This PR adds only this audit record.

## Follow-up (not in this PR)

- Add a `SECURITY.md` that points to the root Conxian security policy, or change the
  README badge to make clear it is a CI scan status rather than a policy document.

## Next session

`conxian.github.io` (L2 docs). Then `.github`, `.github-private`,
`conxian-tenant0-access`, `dual-spiral-research-extension`, `governance-provider`.
