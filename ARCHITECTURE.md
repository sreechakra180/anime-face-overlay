# Architecture: Character Face Overlay

## Overview

A flat picture on a face looks wrong as soon as the head turns or moves away. Places a drawn character over a face and follows its movement.

## Diagram

```mermaid
flowchart LR
  n0["Webcam<br/><small>Live picture</small>"]
  n1["Face points<br/><small>Eyes and mouth</small>"]
  n2["Best fit<br/><small>Shift, turn, size</small>"]
  n3["Overlay<br/><small>Character on the face</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Main program | `test4.py` | Live version with camera |
| Placement | `overlay.py` | Shared by both programs |
| Test | `overlay_demo.py` | Drawn faces, no camera |

## Data flow

1. Read a frame
2. Find four face points
3. Fit the picture
4. Blend it into the frame

## Key design decisions

- A best fit of four points is stable
- One placement function for test and live use

## Limitations and current status

**Status:** Completed - placement tested, camera not tested

- Not tested with a camera
- The edge of the picture is rough, a transparent PNG would be better
- The character picture belongs to its owner
- Every light pixel (over 240) becomes transparent, also inside the character, for example in the eyes
