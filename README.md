# Downloads Cleaner

[![Tests](https://github.com/Mariyalaraghubhavesh1/Downloads-Cleaner/actions/workflows/tests.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/Downloads-Cleaner/actions/workflows/tests.yml) · [MIT License](LICENSE)

A safe, preview-first Python utility that organizes a chosen folder into file-type categories. It never deletes files.

## Features
- Preview planned moves before changing anything
- Categorize documents, images, archives, audio, video, and code files
- Avoid overwriting by generating unique destination names
- Ignore folders and leave unknown extensions in an **Other** category

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Choose your Downloads folder, scan it, review the plan, then select **Organize files**.

**Why this app is local-first:** a hosted server cannot safely access or organize files in your personal device's Downloads folder. Run it on your own computer to use it with local files.

## Tests
```bash
python -m pytest -q
```

## Screenshots
See [screenshots/README.md](screenshots/README.md) for guidance on capturing the local app. No mock screenshot is presented as a real capture.

## Stack
Python · pathlib · Streamlit · pytest

## Portfolio overview
See [PORTFOLIO.md](PORTFOLIO.md) for the five-project utility portfolio.

## License
Distributed under the [MIT License](LICENSE).
