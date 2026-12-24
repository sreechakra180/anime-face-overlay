# Character Face Overlay

Places a drawn character over a face and follows its movement.

<!-- demo:start -->
[![Watch the demo of Character Face Overlay](https://sreechakra180.github.io/project-videos/anime-face-overlay/thumb.jpg)](https://sreechakra180.github.io/project-videos/anime-face-overlay/)

**[Watch the video](https://sreechakra180.github.io/project-videos/anime-face-overlay/)** (2:57, AI voice) · [Google Drive](https://drive.google.com/file/d/1loV57uZsOHTFVTaMqiGJotcuf2zdmRiV/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/anime-face-overlay/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - placement tested, camera not tested
<!-- demo:end -->

## The problem

A flat picture on a face looks wrong as soon as the head turns or moves away.

## What it does

- Follows position, turn and size
- Uses only four face points
- Works with your own picture
- Test without a camera

## How it works

```mermaid
flowchart LR
    n00["Webcam<br/>Live picture"]
    n10["Face points<br/>Eyes and mouth"]
    n20["Best fit<br/>Shift, turn, size"]
    n30["Overlay<br/>Character on the face"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
```

| Part | Where | What it does |
|---|---|---|
| Main program | `test4.py` | Live version with camera |
| Placement | `overlay.py` | Shared by both programs |
| Test | `overlay_demo.py` | Drawn faces, no camera |

## Design decisions

- A best fit of four points is stable
- One placement function for test and live use

## Run it

```
pip install opencv-python mediapipe numpy
python overlay_demo.py
python test4.py
```

## Built with

Python, MediaPipe, OpenCV

## Known limits

- Not tested with a camera
- The edge of the picture is rough, a transparent PNG would be better
- The character picture belongs to its owner
