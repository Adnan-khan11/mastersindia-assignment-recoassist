# Gemini API troubleshooting

RecoAssist displays the upstream HTTP status returned by Gemini. The API key is never shown in the UI.

| Status | Typical meaning | What to check |
|---|---|---|
| 400 | Invalid request, unsupported field or schema | Model/API request configuration |
| 401 | Authentication failure | Key value, key type and whether the complete key was pasted |
| 403 | Permission or project restriction | AI Studio project status, verification, key restrictions and billing/tier eligibility |
| 429 | Quota or rate limit | Model quota and rate limits in AI Studio |
| 503 | Temporary service unavailability / overload | Wait briefly and retry; app retries twice automatically |

The default model is `gemini-3.5-flash-lite`. To override it in Windows CMD for one session:

```cmd
set GEMINI_MODEL=gemini-3.8-flash
python start_demo.py
```

Do not create multiple keys or upgrade billing until the exact error and project status are understood. API access and model availability can vary by project, account and region.
