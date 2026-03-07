import cv2
import numpy as np
import mediapipe as mp

# ====== CONFIGURATION ======
# Path to your anime character image (PNG with transparent background works best)
ANIME_CHARACTER_PATH = "image.png"  # <-- CHANGE THIS TO YOUR ANIME IMAGE

# ====== INITIALIZATION ======
# Initialize MediaPipe Face Mesh
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

# Initialize video capture
cap = cv2.VideoCapture(0)

# Load anime character image
anime_img = cv2.imread(ANIME_CHARACTER_PATH, cv2.IMREAD_UNCHANGED)
if anime_img is None:
    raise ValueError(f"Could not load anime image from {ANIME_CHARACTER_PATH}")

# Check if image has alpha channel (transparency)
if anime_img.shape[2] == 4:
    # Image has alpha channel
    anime_rgb = anime_img[:, :, :3]
    anime_alpha = anime_img[:, :, 3] / 255.0
    anime_mask = np.stack([anime_alpha] * 3, axis=2)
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

# Get anime image dimensions
anime_h, anime_w = anime_rgb.shape[:2]

# ====== MAIN PROCESSING LOOP ======
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Convert frame to RGB for MediaPipe
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process with MediaPipe
    results = face_mesh.process(rgb_frame)
    
    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            # Get image dimensions
            img_h, img_w, _ = frame.shape
            
            # Extract key points (eyes and mouth corners)
            left_eye = (int(face_landmarks.landmark[33].x * img_w), 
                        int(face_landmarks.landmark[33].y * img_h))
            right_eye = (int(face_landmarks.landmark[263].x * img_w), 
                         int(face_landmarks.landmark[263].y * img_h))
            mouth_left = (int(face_landmarks.landmark[61].x * img_w), 
                          int(face_landmarks.landmark[61].y * img_h))
            mouth_right = (int(face_landmarks.landmark[291].x * img_w), 
                           int(face_landmarks.landmark[291].y * img_h))
            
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
                (frame.shape[1], frame.shape[0]),
                flags=cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT,
                borderValue=0
            )
            
            # Warp the alpha mask
            warped_mask = cv2.warpAffine(
                anime_mask,
                M,
                (frame.shape[1], frame.shape[0]),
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