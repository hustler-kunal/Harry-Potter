# Harry Potter Invisibility Cloak

An OpenCV-based invisibility cloak effect that makes objects disappear in real-time using color detection and background replacement.

## 🎯 Features

- Real-time invisibility effect using your webcam
- Automatic color calibration from towel image
- Interactive HSV color adjustment with trackbars
- Background recapture functionality
- Support for any colored cloth (blue, green, red, etc.)

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Webcam

### Installation

1. Clone this repository:
```bash
git clone https://github.com/CodeXpert/Harry-Potter.git
cd Harry-Potter
```

2. Install required packages:
```bash
pip install opencv-python numpy
```

### Usage

1. **Run the main script:**
```bash
python main.py
```

2. **Initial Setup:**
   - When prompted, **move completely out of the camera frame**
   - Wait for 3 seconds while the background is captured
   - The program will capture 30 frames to create a stable background

3. **Create the Invisibility Effect:**
   - Hold a colored cloth (blue/green works best) in front of the camera
   - The cloth will become "invisible" showing the background instead
   - Use the trackbar sliders to adjust color detection if needed

4. **Controls:**
   - Press **'b'** - Recapture background (move out of frame first!)
   - Press **'q'** - Quit the program

### Color Calibration

If your cloth isn't detected properly, you can:

1. **Automatic Calibration** (Recommended):
   - Take a photo of your cloth and save it as `towel.png.jpg`
   - Run the analyzer:
   ```bash
   python analyze_towel.py
   ```
   - The script will automatically detect optimal HSV values

2. **Manual Calibration**:
   - Adjust the trackbars in the "Color Adjustment" window
   - Watch the "Mask" window - your cloth should appear WHITE
   - **Lower H/S/V**: Minimum color values to detect
   - **Upper H/S/V**: Maximum color values to detect

## 🎨 HSV Color Ranges

Common cloth colors and their HSV ranges:

| Color | Lower HSV | Upper HSV |
|-------|-----------|-----------|
| Blue | [90, 50, 50] | [130, 255, 255] |
| Green | [35, 50, 50] | [85, 255, 255] |
| Red | [0, 50, 50] or [170, 50, 50] | [10, 255, 255] or [180, 255, 255] |
| Light Blue/Cyan | [65, 5, 100] | [100, 255, 255] |

## 📁 Project Structure

```
harry-potter/
├── main.py              # Main invisibility cloak program
├── analyze_towel.py     # Color calibration helper
├── towel.png.jpg        # Your cloth image for calibration
└── README.md            # This file
```

## 🔧 How It Works

1. **Background Capture**: The program captures a static background image when you're not in frame
2. **Color Detection**: Uses HSV color space to detect the specific color of your cloth
3. **Masking**: Creates a mask of detected color regions
4. **Background Replacement**: Replaces the masked regions with the captured background
5. **Real-time Display**: Shows the combined result creating the invisibility effect

## 🎥 Tips for Best Results

- Use a solid, bright-colored cloth (avoid patterns)
- Ensure good, even lighting
- The cloth color should contrast with your clothing and background
- Keep the camera stable during use
- Avoid shadows on the cloth

## 🐛 Troubleshooting

**Problem**: Cloth not detected
- Solution: Use `analyze_towel.py` to calibrate colors or adjust trackbars

**Problem**: Background includes me
- Solution: Press 'b' to recapture background, then move out of frame

**Problem**: Camera not opening
- Solution: Check if another application is using the camera

**Problem**: Partial detection only
- Solution: Lower the "Lower S" and "Lower V" trackbar values

## 📝 Requirements

- opencv-python >= 4.0.0
- numpy >= 1.19.0

## 👨‍💻 Developer

**CodeXpert**

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

*Made with ❤️ by CodeXpert*
