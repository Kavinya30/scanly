# Scanly – Smart Document Scanner

A smart document scanner built using **Python, OpenCV, and Streamlit**. Scanly transforms ordinary document photographs into cleaner, enhanced digital scans using computer vision and image processing techniques.

<p align="center">
  <a href="https://scanly-mppwcrntdtk3lxj9vdrxki.streamlit.app/">
    <strong>🚀 Try Scanly Live</strong>
  </a>
</p>

## 📸 Project Preview

<!-- Add your demo image to assets/scanly-demo.png -->
<img width="1157" height="736" alt="WhatsApp Image 2026-12-30 at 4 19 51 PM" src="https://github.com/user-attachments/assets/70b3c7d6-6cf8-42ba-b5fe-876d8ed289c7" />

<p align="center">
  <img src="assets/scanly-demo.png" alt="Scanly document scanner before and after comparison" width="850">
</p>

## ✨ Features

- **Document Image Processing:** Process photographs of handwritten notes and documents.
- **Computer Vision:** Use OpenCV-based image processing techniques to identify and process document regions.
- **Perspective Correction:** Transform document images towards a top-down scanned view.
- **Image Enhancement:** Improve readability with high-contrast, black-and-white processing.
- **Interactive Interface:** Upload and process images through a simple Streamlit web application.
- **Live Deployment:** Access the application online without installing it locally.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and computer vision |
| NumPy | Numerical and array operations |
| Streamlit | Interactive web interface |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Application deployment |

## ⚙️ How It Works

Scanly uses a computer vision workflow to turn a regular document photograph into a processed scan.

1. **Image Input:** Upload an image containing a document.
2. **Preprocessing:** Prepare the image for computer vision operations.
3. **Edge Detection:** Identify prominent edges in the image.
4. **Contour Detection:** Locate the document boundary.
5. **Perspective Transformation:** Correct the document's perspective to produce a top-down view.
6. **Image Enhancement:** Apply image processing techniques to improve contrast and readability.
7. **Output:** Display the processed document.

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/scanly.git
cd scanly
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 📁 Project Structure

```text
scanly/
│
├── app.py
├── scanner/
│   ├── __init__.py
│   ├── detection.py
│   ├── transform.py
│   └── filters.py
│
├── tests/
├── assets/
│   └── scanly-demo.png
│
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## 🧠 Concepts Explored

- Image preprocessing
- Grayscale conversion
- Gaussian blur
- Canny edge detection
- Contour detection
- Four-point perspective transformation
- Image thresholding
- Python application development
- Web application deployment

## 🌐 Live Application

**Try Scanly:** https://scanly-mppwcrntdtk3lxj9vdrxki.streamlit.app/

## 🎯 Project Goal

The goal of Scanly is to explore practical computer vision techniques by building a useful, accessible document-scanning application. It combines image processing, Python development, and web deployment into one end-to-end project.

---

**Built with Python, OpenCV, and Streamlit.**
