![Banner](banner.png)

# Face Recognition with Python

A simple real-time face recognition project that works with your webcam or your phone camera. Add a photo of someone, run the script, and it tells you who's in front of the camera.

I built this as a learning project using DeepFace and OpenCV, and it's easy to extend.

## How it works

1. The script reads every photo in the `rostos/` folder and turns each face into a numeric fingerprint (an embedding).
2. It opens your camera and looks for faces in the video.
3. Each face it finds is compared against the saved fingerprints.
4. If it's close enough to one of them, it shows the name. If not, it shows "Desconhecido" (unknown).

The analysis runs in a separate thread, so the video stays smooth.

## Requirements

- Python 3.10 or newer
- A webcam, or a phone with [Iriun Webcam](https://iriun.com/) installed

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

The first run downloads the Facenet model, so you'll need an internet connection.

## Usage

1. Create a folder called `rostos` next to `main.py`.
2. Add one photo per person. The file name becomes the person's name (for example, `maria.jpg`). Use a clear, front-facing photo with good lighting and only one face.
3. Run:

```bash
python main.py
```

4. Press **Q** to close the window.

## Choosing a camera

At the top of `main.py` you'll find:

```python
CAMERA = 0
```

- `0` is usually the built-in webcam.
- Other numbers (`1`, `2`, `3`) may be a phone camera via Iriun, or a virtual camera like OBS.

If the wrong camera opens, change the number and run it again.

## Tuning

```python
LIMIAR = 0.40
```

This is the matching threshold. Lower values are stricter (fewer false matches), and higher values are more forgiving. If it doesn't recognize you, try `0.50`. If it confuses people, try `0.35`.

## Privacy

A face is biometric data. Please don't commit real photos to a public repository, and only register people who have agreed to it. The `rostos/` folder is ignored in this repo for that reason.

## Ideas for next steps

- Register new faces directly from the camera
- Log names and timestamps to a CSV file (attendance)
- Add liveness detection so a photo can't fool the system
- Store embeddings in a database instead of re-reading photos on every start

## Built with

- [DeepFace](https://github.com/serengil/deepface)
- [OpenCV](https://opencv.org/)
- [NumPy](https://numpy.org/)

## License

MIT. Feel free to use it, learn from it, and make it better.
