# THREAT-MODEL — leviathan-devops/gek-v4-live-test-sandbox

threat-model-format: 1

## Trust Boundaries
- Untrusted PR head commits and diffs are evaluated strictly as DATA.
- Base policy (`.gek/macro-policy.json`) and sealed invariants (`.gek/sealed-invariants.json`) load strictly from `origin/main`.
- Server macro judgment calls Google Gemini Decisions API directly via OIDC-gated Edge relay; zero laptop hop.

## Protected Assets
- `.github/**`, `.gek/**`, and `THREAT-MODEL.md` (CODEOWNERS locked).
- `main` branch integrity and `refs/notes/jesl-verdict` provenance bus.

## Failure Posture
- Fail-closed (`RULING-1`): missing OIDC, malformed JSON, duplicate keys, abstentions, or unavailable judge keep PR RED.
