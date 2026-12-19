# OpenCV Green Object Tracker

Real-time green object detection and tracking in Python using OpenCV HSV colour masking, contour filtering, and bounding boxes.

## Demo

### Live Tracking Video
<!-- To show an inline player, delete the line below and drag-and-drop Color_Tracker_.mp4 directly into GitHub's README editor -->
▶️ **[Watch Demo Video (`Color_Tracker_.mp4`)](https://github.com/jayysthetikz/opencv-green-object-tracker/blob/main/Color_Tracker_.mp4?raw=true)**

### Detection Screenshots

**Smooth green object (gourd — clean, solid mask):**
![Gourd detection](Image_1.png)

**Textured green object (potted plant — clustered mask):**
![Potted plant detection](Image_2.png)

## About the Project

This project captures live webcam frames and isolates green objects in real time by converting the video feed into the HSV colour space. It demonstrates the full classic computer vision pipeline—from colour thresholding and noise filtering to live bounding-box visualization.

### How It Works
1. **Capture & Flip:** Reads frames from the webcam and mirrors them horizontally (`cv2.flip`).
2. **HSV Thresholding:** Converts each frame from BGR to HSV and builds a binary mask for green hues.
3. **Contour Extraction:** Detects external object boundaries using `cv2.findContours` (`RETR_EXTERNAL`, `CHAIN_APPROX_SIMPLE`).
4. **Noise Filtering:** Ignores small background speckles by filtering contours with `cv2.contourArea(contour) > 500`.
5. **Visualization:** Draws bounding boxes (`cv2.boundingRect` + `cv2.rectangle`) on the live `Frame` window alongside the binary `Mask` window.

## Setup & Run

```bash
git clone [https://github.com/jayysthetikz/opencv-green-object-tracker.git](https://github.com/jayysthetikz/opencv-green-object-tracker.git)
cd opencv-green-object-tracker
pip install -r requirements.txt
python Color_Detection.py
