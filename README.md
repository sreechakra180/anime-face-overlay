# AnimeFaceReplace - Face Mesh Overlay Tool

A high-performance real-time computer vision application tracking facial landmarks and overlaying anime character masks using dlib and MediaPipe Face Mesh.

# Overview
Real-time graphic overlays on human faces often suffer from alignment drift, lag, and poor perspective mapping when faces rotate. `AnimeFaceReplace` provides a high-fidelity face overlay tool. Using OpenCV, it captures webcam video streams, detects faces via dlib or MediaPipe Face Mesh, maps 68 spatial landmarks, and overlays an anime character mask, applying rotation offsets and perspective warps in real time.

# Core Engineering Highlights
* **Facial Landmark Mapping**: Details 68 landmark coordinates using dlib and MediaPipe Face Mesh (with refined iris tracking).
* **Perspective Warping & Alpha Masking**: Calculates coordinate transformation matrices to rotate, scale, and warp overlays to match the user's pose.
* **Dynamic Face Masking**: Uses alpha channels to blend transparent graphic overlays over live frames.
* **Optimized Video Capturing**: Configures OpenCV preprocessing pipelines to run frames at low latency.

# System Architecture
```mermaid
graph TD
    Cam[Webcam Video Stream] --> |Capture Frame| Pre[OpenCV Preprocessor]
    Pre --> |Face Detection| Landmarks[dlib / MediaPipe Face Mesh]
    Landmarks --> |Calculate Angles & Scales| Warp[Perspective Warp Engine]
    Warp --> |Blend Layers| Blend[Alpha Mask Blender]
    Blend --> |Render Frame| Output[Live Video Output]
```
* **Ingestion Layer**: Captures video frames and optimizes contrast/resolutions.
* **Landmarks Processor**: Maps facial geometries and calculates head tilt.
* **Graphics Compositor**: Warps and overlays graphic masks over video frames.

# Tech Stack & Engineering Rationale
* **Python** -> Rapid prototyping and access to computer vision libraries.
* **OpenCV** -> High-performance, real-time image processing and camera capture.
* **dlib / MediaPipe** -> Production-tested, low-latency landmark tracking.
* **NumPy** -> Fast matrix math for coordinate mapping and image blending.

# Engineering Challenges Solved
* **Overlay Drifting on Face Rotations**: 2D graphic overlays look flat and drift when users turn their heads. The tool solves this by calculating rotation angles from facial landmark ratios (e.g. nose-to-jaw distances), warping the overlay image using affine transformations to match the user's pose, ensuring a stable fit.

# Future Expansion
* **3D Mask Modeling**: Import 3D OBJ models and render them over landmarks using OpenGL.
* **Expression Mapping**: Map landmark movements (smiles, blinks) to trigger animations on the overlay mask.
* **Webcam Virtual Driver**: Output the composited video feed as a virtual camera source for Zoom or Discord.

# Developer Notes
This tool was designed to explore facial landmark tracking. Prototyping compared dlib's model against MediaPipe's Face Mesh, optimizing image blending operations to achieve smooth, real-time rendering.
