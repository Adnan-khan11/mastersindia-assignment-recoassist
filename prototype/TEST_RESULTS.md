# Local verification results

- `python -m unittest discover -s tests -v`: 15 tests passed.
- Tests cover deterministic amount differences, raw GSTIN minimisation, missing GSTR-2B records, GSTIN comparison edge cases, mocked Gemini response parsing, provider error diagnostics, bounded 503 retries, hosted secret checks, and Basic Authentication checks.
- Local HTTP smoke test passed for `/healthz`, password challenge, authenticated root/static asset/API health access, and unauthenticated API rejection.

These checks use mocked provider responses and a local HTTP server. They do not prove model quality, public deployment availability, or customer validation. The user previously completed one successful live Gemini response on synthetic data before the final hosting configuration. A live retest on the deployed URL is still required.
