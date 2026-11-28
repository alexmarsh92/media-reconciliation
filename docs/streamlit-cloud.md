# Hosting the demo on Streamlit Community Cloud

The demo runs offline on synthetic data, so it can be hosted for free with no secrets.

1. Sign in at share.streamlit.io with the GitHub account that owns this repo and authorize access to it.
2. Create app: repository `alexmarsh92/media-reconciliation`, branch `main`, main file path `app.py`.
3. Advanced settings: Python 3.12 or newer (`pandas==3.0.6` needs 3.11+). Secrets: none.
4. Deploy. Dependencies come from `requirements.txt` at the repo root. `app.py` imports `media_recon` from the repo root, so no package install is needed.

The app reads `data/synthetic` (committed) and writes `data/output` (git-ignored) at run time. Cloud storage is ephemeral, which is fine here.

Optional LLM extraction is off by default and needs a local endpoint, so it is not available on Cloud.
