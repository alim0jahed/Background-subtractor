import numpy as np
import cv2  as cv


fgbg = cv.createBackgroundSubtractorMOG2()

capture = cv.VideoCapture(0)
while True:
    ret, frame = capture.read()

    mask = fgbg.apply(frame)
    cv.imshow('Original', frame)
    cv.imshow('MOG', mask)
    key = cv.waitKey(30) & 0xff
    if key == 27:
        break

capture.release()
cv.destroyAllWindows()