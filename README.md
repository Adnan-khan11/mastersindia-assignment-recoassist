# Masters India APM Assignment | RecoAssist

RecoAssist is an AI-assisted investigation layer for GST reconciliation exceptions. It is a concept prototype built with synthetic invoice records. It does not connect to Masters India, GSTN, an ERP, a production database, or a live email provider, and it does not make tax, ITC eligibility, or filing decisions.

## Submission contents

- `deliverables/MastersIndia_RecoAssist_Assignment.pptx` — six-slide assignment deck.
- `deliverables/MastersIndia_RecoAssist_Reflection.docx` — 475-word reflection.
- `prototype/` — runnable browser demo, React source, Python backend, Gemini integration, tests and deployment configuration.
- `research_sources.md` — public product/domain references.

## Run locally on Windows

1. Install Python 3.10 or newer.
2. Open a terminal in the `prototype` folder.
3. Run `python start_demo.py`.
4. At the hidden prompt, enter your own Gemini API key. The key is kept in the local server process; do not commit it or share it.
5. Open `http://localhost:8000/demo.html`.
6. Select a synthetic exception and click **Generate with Gemini**. The default model is `gemini-3.5-flash-lite`.
7. Stop the server with `Ctrl+C`.

If you do not supply a Gemini key, use the clearly labelled sample preview where available.

## Automated tests

From the `prototype` folder, run:

```bash
python -m unittest discover -s tests -v
```

The suite uses mocked provider responses. Passing tests do not establish live model accuracy or customer validation.

## Security

- Do not add `.env`, API keys, reviewer passwords or other secrets to this repository.
- For hosting, set `GEMINI_API_KEY` and `RECOASSIST_ACCESS_PASSWORD` as server-side environment secrets.
- Use only the synthetic data included in this demo.

## Research and validation status

The problem and persona are hypotheses grounded in public product documentation. No finance/GST user interviews or usability sessions have been completed. Do not describe the problem as customer-validated or claim measured time savings, accuracy, adoption or business impact.

## Hosting

A Render Blueprint configuration is included in `prototype/render.yaml`. Public deployment is optional for this assignment because the brief accepts a prototype link **or a code repository**. To deploy, follow `prototype/DEPLOY_RENDER.md` and configure the secrets in the hosting provider, never in source control.
