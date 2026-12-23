# Webcam Motion Detector

Detect movement from a connected webcam in real time with Python and OpenCV. The application compares consecutive frames, filters small changes, and draws a green rectangle around each detected motion region.

## Features

- Real-time webcam preview
- Motion regions highlighted with bounding boxes
- Motion status overlay
- Selectable camera device and capture resolution
- Tunable pixel threshold and minimum contour area
- Safe cleanup when pressing `q`, closing the window, or encountering a camera error
- Automated tests and GitHub Actions verification

## Requirements

- Python 3.9 or newer
- A webcam accessible by the operating system
- An OpenCV-compatible display environment

## Installation

```sh
python -m venv .venv
```

Activate the environment, then install the dependency.

```sh
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS or Linux
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the detector

```sh
python app.py
```

Press `q` to quit. Closing the preview window also stops the application.

## Command-line options

| Option | Default | Description |
| --- | ---: | --- |
| `--camera INDEX` | `0` | Webcam device index |
| `--threshold VALUE` | `25` | Pixel difference required to count as motion |
| `--min-area VALUE` | `500` | Minimum changed contour area in pixels |
| `--width PIXELS` | camera default | Requested capture width |
| `--height PIXELS` | camera default | Requested capture height |
| `--version` | — | Print the application version |

Examples:

```sh
python app.py --camera 1
python app.py --threshold 35 --min-area 800
python app.py --width 1280 --height 720
python app.py --version
```

## How detection works

1. Capture a frame from the selected webcam.
2. Convert it to grayscale and blur it to reduce camera noise.
3. Compare it with the previous frame.
4. Threshold and dilate the difference mask.
5. Discard small contours and draw boxes around the remaining regions.

Increase `--threshold` or `--min-area` when lighting changes trigger too many detections. Lower them when small movements are being missed.

## Run tests

```sh
python -m unittest discover -s tests -v
```

On Windows PowerShell, use `./run_tests.ps1` when that helper is available. The same suite runs automatically for pushes and pull requests through GitHub Actions.

## Troubleshooting

If the camera cannot be opened, check camera permissions, close other applications using it, and try another device index with `python app.py --camera 1`.

For too many detections, try `python app.py --threshold 40 --min-area 1000`. For missed movement, try `python app.py --threshold 15 --min-area 200`.

## Project structure

```text
app.py                  Application entry point and detection loop
requirements.txt        Runtime dependency
tests/test_app.py       Automated motion-detection tests
.github/workflows/      Continuous integration workflow
```

## License

This project is available for personal and educational use. Add a formal license file before redistributing it as a library or product.
