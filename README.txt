AgeLens AI - files and setup

Files:
- index.html: frontend (HTML + CSS + JavaScript)
- app.py: Flask backend + DeepFace age estimation
- requirements.txt: Python dependencies

To run on a computer:
1. Install Python 3.10+ (compatible versions vary by TensorFlow/DeepFace).
2. Open a terminal in this folder.
3. Run: pip install -r requirements.txt
4. Run: python app.py
5. Open http://127.0.0.1:5000 in your browser.

Android note:
VS Code Web on Android is only a code editor and does not run this Flask backend.
DeepFace/TensorFlow setup on Android is difficult and may not install on a phone.
This package is intended to be run in a compatible Python environment.
The age output is an approximate appearance-age estimate, not actual age.
