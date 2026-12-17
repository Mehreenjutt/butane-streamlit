# Butane Soft Sensor — Streamlit package

This package runs the supplied original `index.html` inside a Streamlit page.
The original HTML/CSS/JavaScript and embedded model data are preserved.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start Streamlit:

   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud

1. Create a new GitHub repository.
2. Upload **all three files**: `app.py`, `index.html`, and `requirements.txt`.
3. Go to https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app**, select your repository and branch.
5. Set the main file path to `app.py`, then deploy.

## Important notes

- Keep `index.html` in the same folder as `app.py`.
- This is an exact-source wrapper, not a native Python rewrite of the model.
- The original app runs in an embedded browser frame inside Streamlit. The page has its own scrolling area.
- Google Fonts are referenced by the original HTML, so an internet connection may be needed for that font. The app's embedded JavaScript/model data are included in `index.html`.
