# Downloads Cleaner

A safe, preview-first Python utility that organizes a chosen folder into file-type categories. It never deletes files.

## Portfolio overview
See [PORTFOLIO.md](PORTFOLIO.md) for the complete five-project portfolio and live demo links.

## Features
- Preview planned moves before changing anything
- Categorize common documents, images, archives, audio, video and code files
- Avoid overwriting by generating a unique destination name
- Ignore folders and leave unknown extensions in an **Other** category

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Choose your Downloads folder, scan it, review the plan, then select **Organize files**. This app is intentionally local-first because a hosted app cannot safely organize files on your personal device.

## Tests
```bash
pytest -q
```

## Screenshots
Run the app locally and add genuine screenshots to `screenshots/`. No sample screenshot is presented as a real app capture.

## Stack
Python · pathlib · Streamlit · pytest

## License
MIT
