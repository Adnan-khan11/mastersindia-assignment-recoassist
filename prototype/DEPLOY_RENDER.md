# Deploy RecoAssist on Render (free web service)

This project is configured for Render's Docker web service and Blueprint flow. The repository includes `render.yaml`, so Render can create the service and prompt for secret values.

## Before you start

- A GitHub account
- A Render account
- A Google Gemini API key
- Do not put the Gemini API key or reviewer password in GitHub or in this file

## 1. Create a GitHub repository using the browser

1. Download and extract `RecoAssist_Render_GitHub_Ready.zip`.
2. Open https://github.com/new.
3. Repository name: `recoassist-gst-investigation`.
4. Choose **Private** (recommended). Do not add a README, .gitignore, or license because the project already contains files.
5. Create the repository.
6. On the empty repository page, choose **Add file → Upload files**.
7. Drag the extracted project folder's contents into the upload area. Ensure `render.yaml`, `Dockerfile`, `server.py`, `demo.html`, `standalone.js`, `data.js`, `src/`, and `tests/` are present at the repository root. Do not upload a ZIP inside the repository; upload the extracted files and folders.
8. Commit the files to the `main` branch.

GitHub's browser upload supports files or folders, up to 100 files per batch and 25 MiB per file. See https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository.

## 2. Create the Render service from the Blueprint

1. Open https://dashboard.render.com/blueprints.
2. Choose **New Blueprint Instance** (or the equivalent create-Blueprint action).
3. Connect your GitHub account when Render asks. Authorize access to the new repository.
4. Select `recoassist-gst-investigation` and its `main` branch.
5. Render reads `render.yaml` and shows one Docker web service with the **Free** plan.
6. During the initial Blueprint setup, provide the two prompted secrets:
   - `GEMINI_API_KEY`: your Google AI Studio key
   - `RECOASSIST_ACCESS_PASSWORD`: create a new, strong, one-off password for HR
7. Confirm the service plan is **Free** before applying. Do not select a paid compute plan.
8. Apply/create the Blueprint and wait for the deployment to finish.

If Render does not prompt for a secret, open the created service → **Environment** and add the missing variable there. Save and redeploy.

## 3. Verify the live app

1. In Render, wait for the service status to show **Live**.
2. Open the service's `onrender.com` URL.
3. At the browser sign-in prompt, use username `reviewer` and the password you set for `RECOASSIST_ACCESS_PASSWORD`.
4. Check `/healthz` on the same domain. It should return `{"ok": true}`.
5. Open the dashboard, select a synthetic invoice and click **Generate with Gemini**.
6. Confirm the UI says **LIVE GEMINI RESPONSE** and shows the configured model.
7. Test the “Missing in GSTR-2B” case. The GSTIN must be shown as not comparable when there is no corresponding GSTR-2B record.
8. Open the app URL in an incognito/private browser window and verify the password prompt appears.

## 4. Share with HR

Share the HTTPS `onrender.com` URL and the one-off reviewer password. Send the password separately from the URL where practical. Do not share the Gemini API key.

## Free plan limitations

- Render free web services spin down after 15 minutes without traffic; the next visit can take about one minute to wake up.
- Free services can restart and have ephemeral local storage. This demo is stateless and uses synthetic data, so it does not depend on persistent local storage.
- Render provides 750 free instance hours per workspace per calendar month. Check your Render workspace usage and any current platform terms.
- Gemini API usage is separate and subject to the Google AI Studio project's available quota and pricing.

## Security and scope

- The Gemini key and reviewer password are environment secrets managed by Render. Never commit them to GitHub.
- Keep the repository private unless you intentionally want the source to be public.
- The app uses synthetic records only. Do not enter real GSTINs, invoice documents, or customer information.
- The demo has a single shared Basic Auth password and a lightweight in-memory request limit. This is suitable only for a short assessment demo, not a production service.
- No Masters India, GSTN, ERP, database, or email provider is connected. Email drafting is a local prototype action.
