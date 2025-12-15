import cv2
import numpy as np

def analyze_towel_color(image_path):
    """Analyze towel image and determine optimal HSV color range"""
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image {image_path}")
        return None
    
    # Convert to HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Get the center region of the image (assuming towel is centered)
    h, w = hsv.shape[:2]
    center_h, center_w = h // 2, w // 2
    margin_h, margin_w = h // 4, w // 4
    
    # Sample from center region
    center_region = hsv[center_h - margin_h:center_h + margin_h, 
                        center_w - margin_w:center_w + margin_w]
    
    # Calculate mean and standard deviation for each channel
    h_mean = np.mean(center_region[:, :, 0])
    s_mean = np.mean(center_region[:, :, 1])
    v_mean = np.mean(center_region[:, :, 2])
    
    h_std = np.std(center_region[:, :, 0])
    s_std = np.std(center_region[:, :, 1])
    v_std = np.std(center_region[:, :, 2])
    
    # Create range with margins (2 standard deviations)
    lower_h = max(0, int(h_mean - 2 * h_std))
    upper_h = min(180, int(h_mean + 2 * h_std))
    
    lower_s = max(0, int(s_mean - 2 * s_std))
    upper_s = min(255, int(s_mean + 2 * s_std))
    
    lower_v = max(0, int(v_mean - 2 * v_std))
    upper_v = min(255, int(v_mean + 2 * v_std))
    
    # Ensure reasonable ranges
    if upper_s < 50:
        upper_s = 255  # Very desaturated, open up saturation range
    if upper_v < 50:
        upper_v = 255  # Very dark, open up value range
    
    print(f"\n=== Towel Color Analysis ===")
    print(f"Mean HSV: H={h_mean:.1f}, S={s_mean:.1f}, V={v_mean:.1f}")
    print(f"Std Dev:  H={h_std:.1f}, S={s_std:.1f}, V={v_std:.1f}")
    print(f"\n=== Recommended HSV Range ===")
    print(f"Lower: [{lower_h}, {lower_s}, {lower_v}]")
    print(f"Upper: [{upper_h}, {upper_s}, {upper_v}]")
    
    # Show visualization
    lower_color = np.array([lower_h, lower_s, lower_v])
    upper_color = np.array([upper_h, upper_s, upper_v])
    
    mask = cv2.inRange(hsv, lower_color, upper_color)
    result = cv2.bitwise_and(img, img, mask=mask)
    
    # Resize for display if too large
    max_height = 600
    if img.shape[0] > max_height:
        scale = max_height / img.shape[0]
        img = cv2.resize(img, None, fx=scale, fy=scale)
        mask = cv2.resize(mask, None, fx=scale, fy=scale)
        result = cv2.resize(result, None, fx=scale, fy=scale)
    
    cv2.imshow('Original Towel', img)
    cv2.imshow('Detected (White = Will be Invisible)', mask)
    cv2.imshow('Masked Result', result)
    
    print("\nPress any key to close windows...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    return lower_h, lower_s, lower_v, upper_h, upper_s, upper_v

if __name__ == "__main__":
    result = analyze_towel_color("towel.png.jpg")
    if result:
        print("\n=== To use these values ===")
        print("Copy these lines into main.py or adjust the trackbars to match:")
        l_h, l_s, l_v, u_h, u_s, u_v = result
        print(f"lower_blue = np.array([{l_h}, {l_s}, {l_v}])")
        print(f"upper_blue = np.array([{u_h}, {u_s}, {u_v}])")
