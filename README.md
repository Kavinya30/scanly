# Scanly

A small document scanner built with Python, OpenCV and Streamlit.

## Features
- Automatic page detection, with manual corner adjustment
- Perspective correction to a top-down view
- Black and white, grayscale, enhanced and original colour filters
- Upload or camera input, original and scan side by side
- PNG and PDF download

## Run locally
Needs Python 3.12 or newer.

    python -m venv .venv
    .venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

## Use
1. Upload a photo or take one.
2. If the pink outline is wrong, turn on "Adjust corners".
3. Pick a filter and download.

For best detection, show all four corners on a contrasting background.

## Tests
    pip install -r requirements-dev.txt
    python -m pytest

## Project layout
- `app.py`: interface and file export
- `scanner/detector.py`: edge and corner detection
- `scanner/transform.py`: perspective correction
- `scanner/filters.py`: scan filters

## Limits
Detection can fail on low contrast, busy backgrounds, curled pages or hidden corners.

## Screenshots
Add images to a `screenshots/` folder and link them here.
