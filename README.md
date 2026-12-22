# Webcam Motion Detector

A Python and OpenCV project for detecting motion in a local webcam feed.

```sh
python -m pip install -r requirements.txt
python app.py
# Use another camera device when needed
python app.py --camera 1
# Tune sensitivity for a noisy or low-light scene
python app.py --threshold 35 --min-area 800
# Show the app version
python app.py --version
# Hide motion rectangles while keeping the status label
python app.py --no-boxes
# Hide the text status label
python app.py --no-status
# Request a wider, higher-resolution preview
python app.py --width 1280 --height 720
```

The app draws green boxes around areas that moved between consecutive frames. Press `q` or close the preview window to exit.

Run the automated motion-detection checks with:

```sh
python -m unittest discover -s tests -v
```

On Windows PowerShell, the same checks can be run with `./run_tests.ps1`.
