import cv2
import numpy as np
import mediapipe as mp
import os

# ====== CONFIGURATION ======
# Path to your anime character image (PNG with transparent background works best)
# Get the directory where the script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ANIME_CHARACTER_PATH = os.path.join(SCRIPT_DIR, "image.png")  # <-- CHANGE THIS TO YOUR ANIME IMAGE

# ====== INITIALIZATION ======
# Initialize MediaPipe Face Mesh
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    refine_landmarks=True,
    static_image_mode=False,
    max_num_faces=1,
    min_detection_confidence=0.5
)

# Initialize video capture
cap = cv2.VideoCapture(0)

# Load anime character image
print(f"Loading anime image from: {ANIME_CHARACTER_PATH}")
if not os.path.exists(ANIME_CHARACTER_PATH):
    raise FileNotFoundError(f"Anime image not found at: {ANIME_CHARACTER_PATH}")

anime_img = cv2.imread(ANIME_CHARACTER_PATH, cv2.IMREAD_UNCHANGED)
if anime_img is None:
    raise ValueError(f"Could not load anime image from {ANIME_CHARACTER_PATH}")

# Check if image has alpha channel (transparency)
if anime_img.shape[2] == 4:
    # Image has alpha channel
    anime_rgb = anime_img[:, :, :3]
    anime_alpha = anime_img[:, :, 3] / 255.0
    anime_mask = np.stack([anime_alpha] * 3, axis=2)
    print("Loaded image with alpha channel (transparency)")
else:
    # Image doesn't have alpha channel - create a mask
    anime_rgb = anime_img
    # Convert to grayscale for mask creation
    gray = cv2.cvtColor(anime_rgb, cv2.COLOR_BGR2GRAY)
    
    # Create mask using thresholding (adjust threshold as needed)
    _, mask = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
    
    # Apply morphological operations to clean up the mask
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    
    # Normalize and create 3-channel mask
    anime_alpha = mask / 255.0
    anime_mask = np.stack([anime_alpha] * 3, axis=2)
    print("Loaded image without alpha channel - created mask automatically")

# Get anime image dimensions
anime_h, anime_w = anime_rgb.shape[:2]
print(f"Anime image dimensions: {anime_w}x{anime_h}")

# ====== MAIN PROCESSING LOOP ======
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Get frame dimensions
    frame_h, frame_w, _ = frame.shape
    
    # Convert frame to RGB for MediaPipe
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process with MediaPipe (with image dimensions to fix warning)
    results = face_mesh.process(rgb_frame)
    
    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            # Extract key points (eyes and mouth corners)
            left_eye = (int(face_landmarks.landmark[33].x * frame_w), 
                        int(face_landmarks.landmark[33].y * frame_h))
            right_eye = (int(face_landmarks.landmark[263].x * frame_w), 
                         int(face_landmarks.landmark[263].y * frame_h))
            mouth_left = (int(face_landmarks.landmark[61].x * frame_w), 
                          int(face_landmarks.landmark[61].y * frame_h))
            mouth_right = (int(face_landmarks.landmark[291].x * frame_w), 
                           int(face_landmarks.landmark[291].y * frame_h))
            
            # Define key points for alignment in anime image
            src_pts = np.array([
                [0, anime_h//3],          # Left eye position in anime image
                [anime_w, anime_h//3],    # Right eye position in anime image
                [0, 2*anime_h//3],        # Mouth left in anime image
                [anime_w, 2*anime_h//3]   # Mouth right in anime image
            ], dtype=np.float32)
            
            dst_pts = np.array([
                left_eye,
                right_eye,
                mouth_left,
                mouth_right
            ], dtype=np.float32)
            
            # Compute affine transformation
            M = cv2.estimateAffinePartial2D(dst_pts, src_pts)[0]
            
            # Warp anime character to match face position and orientation
            warped_anime = cv2.warpAffine(
                anime_rgb, 
                M, 
                (frame_w, frame_h),
                flags=cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT,
                borderValue=0
            )
            
            # Warp the alpha mask
            warped_mask = cv2.warpAffine(
                anime_mask,
                M,
                (frame_w, frame_h),
                flags=cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT,
                borderValue=0
            )
            
            # Blend the anime character with the frame
            frame = (frame * (1 - warped_mask) + warped_anime * warped_mask).astype(np.uint8)
    
    # Display the result
    cv2.imshow('Anime Face Replacement', frame)
    
    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()