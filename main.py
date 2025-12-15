import cv2
import numpy as np
import time

# ==========================================
# Harry Potter Invisibility Cloak
# Developer: CodeXpert
# ==========================================

def create_background(cap, num_frames=30):
    print("\n" + "="*50)
    print("MOVE OUT OF FRAME NOW!")
    print("Background capture starting in 3 seconds...")
    print("="*50)
    time.sleep(3)
    
    print("Capturing background...")
    backgrounds = []
    for i in range(num_frames):
        ret, frame = cap.read()
        if ret:
            backgrounds.append(frame)
            if (i+1) % 10 == 0:
                print(f"Captured {i+1}/{num_frames} frames")
        else:
            print(f"Warning: Could not read frame {i+1}/{num_frames}")
        time.sleep(0.1)
    
    if backgrounds:
        print("Background captured successfully!\n")
        return np.median(backgrounds, axis=0).astype(np.uint8)
    else:
        raise ValueError("Could not capture any frames for background")

def create_mask(frame, lower_color, upper_color):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower_color, upper_color)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8), iterations=1)
    return mask

def apply_cloak_effect(frame, mask, background):
    mask_inv = cv2.bitwise_not(mask)
    fg = cv2.bitwise_and(frame, frame, mask=mask_inv)
    bg = cv2.bitwise_and(background, background, mask=mask)
    return cv2.add(fg, bg)

def nothing(x):
    pass

def main():
    print("=" * 60)
    print("  Harry Potter Invisibility Cloak - by CodeXpert")
    print("=" * 60)
    print("OpenCV version:", cv2.__version__)

    # Try different camera indices
    cap = None
    for camera_idx in [0, 1, 2]:
        print(f"Trying camera index {camera_idx}...")
        cap = cv2.VideoCapture(camera_idx, cv2.CAP_DSHOW)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        if cap.isOpened():
            # Test if we can actually read a frame
            ret, test_frame = cap.read()
            if ret:
                print(f"Successfully opened camera {camera_idx}")
                break
            else:
                cap.release()
        
    if cap is None or not cap.isOpened():
        print("Error: Could not open any camera.")
        return

    try:
        background = create_background(cap)
    except ValueError as e:
        print(f"Error: {e}")
        cap.release()
        return

    # Create a window for trackbars (values calibrated from towel.png.jpg - widened range)
    cv2.namedWindow('Color Adjustment')
    cv2.createTrackbar('Lower H', 'Color Adjustment', 65, 180, nothing)
    cv2.createTrackbar('Lower S', 'Color Adjustment', 5, 255, nothing)
    cv2.createTrackbar('Lower V', 'Color Adjustment', 100, 255, nothing)
    cv2.createTrackbar('Upper H', 'Color Adjustment', 100, 180, nothing)
    cv2.createTrackbar('Upper S', 'Color Adjustment', 255, 255, nothing)
    cv2.createTrackbar('Upper V', 'Color Adjustment', 255, 255, nothing)

    print("Starting main loop.")
    print("Press 'q' to quit")
    print("Press 'b' to recapture background (move out of frame first!)")
    print("Adjust the trackbars to calibrate for your towel color.")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
            time.sleep(1)
            continue

        # Get current trackbar positions
        lower_h = cv2.getTrackbarPos('Lower H', 'Color Adjustment')
        lower_s = cv2.getTrackbarPos('Lower S', 'Color Adjustment')
        lower_v = cv2.getTrackbarPos('Lower V', 'Color Adjustment')
        upper_h = cv2.getTrackbarPos('Upper H', 'Color Adjustment')
        upper_s = cv2.getTrackbarPos('Upper S', 'Color Adjustment')
        upper_v = cv2.getTrackbarPos('Upper V', 'Color Adjustment')

        lower_blue = np.array([lower_h, lower_s, lower_v])
        upper_blue = np.array([upper_h, upper_s, upper_v])

        mask = create_mask(frame, lower_blue, upper_blue)
        result = apply_cloak_effect(frame, mask, background)

        # Show the mask to help with calibration
        cv2.imshow('Mask (White = Detected)', mask)
        cv2.imshow('Invisible Cloak', result)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            print(f"\nFinal HSV values:")
            print(f"Lower: H={lower_h}, S={lower_s}, V={lower_v}")
            print(f"Upper: H={upper_h}, S={upper_s}, V={upper_v}")
            break
        elif key == ord('b'):
            print("\n*** Recapturing background ***")
            try:
                background = create_background(cap)
            except ValueError as e:
                print(f"Error: {e}")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()