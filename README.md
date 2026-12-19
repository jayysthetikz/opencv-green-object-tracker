# OpenCV Green Object Tracker

Real-time webcam script that isolates green objects using HSV colour thresholding, extracts external contours, filters out background noise by area, and draws live bounding boxes around detected objects.

## Demo

Add your cropped side-by-side screenshots here:
- `Image_1.png` — smooth, pale-green object (single clean mask)
- `Image_2.png` — textured, multi-leaf plant (clustered mask)

## How it works
1. Captures live frames from the webcam and mirrors them horizontally (`cv2.flip`).
2. Converts each frame from BGR to HSV and applies a green range mask.
3. Finds external contours (`cv2.findContours` with `RETR_EXTERNAL` and `CHAIN_APPROX_SIMPLE`).
4. Filters out small noise using `cv2.contourArea(contour) > 500`.
5. Draws bounding boxes (`cv2.boundingRect` + `cv2.rectangle`) on the live feed and shows both the binary `Mask` and `Frame` windows.

## Setup & run
```bash
pip install -r requirements.txt
python Color_Detection.py
