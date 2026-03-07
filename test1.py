import cv2
import numpy as np
import dlib
from imutils import face_utils

# ====== CONFIGURATION ======
# Path to your anime character image (PNG with transparent background works best)
ANIME_CHARACTER_PATH = "image.png"  # <-- CHANGE THIS TO YOUR ANIME IMAGE

# Path to dlib's facial landmark predictor
PREDICTOR_PATH = "shape_predictor_68_face_landmarks.dat"

# ====== INITIALIZATION ======
# Initialize video capture
cap = cv2.VideoCapture(0)

# Load dlib's face detector and landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(PREDICTOR_PATH)

# Load anime character image (with alpha channel for transparency)
anime_img = cv2.imread(ANIME_CHARACTER_PATH, cv2.IMREAD_UNCHANGED)
if anime_img is None:
    raise ValueError(f"Could not load anime image from {ANIME_CHARACTER_PATH}")

# Extract anime image and alpha channel
anime_rgb = anime_img[:, :, :3]
anime_alpha = anime_img[:, :, 3] / 255.0

# Create a mask from the alpha channel
anime_mask = np.stack([anime_alpha] * 3, axis=2)

# Get anime image dimensions
anime_h, anime_w = anime_rgb.shape[:2]

# ====== MAIN PROCESSING LOOP ======
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Convert frame to grayscale for face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = detector(gray)
    
    for face in faces:
        # Get facial landmarks
        shape = predictor(gray, face)
        landmarks = face_utils.shape_to_np(shape)
        
        # Calculate face bounding box
        (x, y, w, h) = face_utils.rect_to_bb(face)
        
        # Define key points for alignment (eyes and mouth corners)
        # These points help with proper alignment and movement synchronization
        left_eye = landmarks[36]
        right_eye = landmarks[45]
        mouth_left = landmarks[48]
        mouth_right = landmarks[54]
        
        # Calculate transformation matrix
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