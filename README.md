# RecoAssist | GST Exception Investigation Demo

RecoAssist is an APM assignment prototype. It adds an AI-assisted investigation layer after a GST reconciliation workflow identifies an exception. It uses synthetic records only and does not make tax, ITC eligibility, or filing decisions.

## Deploy on Render

This repository is configured for a Render Docker web service using `render.yaml`.

1. Upload the extracted repository contents to a new GitHub repository (keep it private).
2. In Render, create a new Blueprint instance from that GitHub repository.
3. Confirm the service plan is **Free**.
4. Supply `GEMINI_API_KEY` and `RECOASSIST_ACCESS_PASSWORD` when prompted.
5. Deploy, open the generated `onrender.com` URL, and sign in with username `reviewer` plus your chosen password.
6. Test a live Gemini response before sharing the URL.

See [DEPLOY_RENDER.md](DEPLOY_RENDER.md) for full browser-based steps.

## Run locally on Windows

1. Install Python 3.10+.
2. Run `python start_demo.py` from this folder.
3. Paste your Gemini API key at the hidden prompt.
4. Open http://localhost:8000/demo.html.

## Security and limitations

- Keep API keys and passwords in Render's Environment settings, never in source control.
- All invoice and vendor examples are synthetic. Do not enter real GST or customer data.
- The app does not connect to Masters India, GSTN, an ERP, or a production database.
- The demo is password-protected when `RECOASSIST_ACCESS_PASSWORD` is set.
- A free Render service sleeps after 15 minutes of inactivity and may take about a minute to wake.
- Gemini API availability and usage limits depend on the Google AI Studio project.

## Tests

```bash
python -m unittest discover -s tests -v
```
