import cv2
import numpy as np 

lower = np.array([22, 25, 10])
upper = np.array([90, 255, 255])

video = cv2.VideoCapture(0)

try:
    while True:
        success, frame = video.read()
        if not success:
            break
        
        frame_flipped = cv2.flip(frame, 1)
        hsv = cv2.cvtColor(frame_flipped, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower, upper)
        
        contours, hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if len(contours) != 0:
            for contour in contours:
                if cv2.contourArea(contour) > 500:
                    x, y, w, h = cv2.boundingRect(contour)
                    cv2.rectangle(frame_flipped, (x, y), (x + w, y + h), (0, 0, 255), thickness = 2)
        
        
        cv2.imshow('Mask', mask)
        cv2.imshow('Frame', frame_flipped)
        
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    video.release()
    cv2.destroyAllWindows()
