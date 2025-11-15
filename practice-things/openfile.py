import cv2 as cv
import sys


img = cv.imread("color-wheel.png") #Grab the image

#If the image isn't real, exit w/ error code
if img is None:
    sys.exit("Could not read image")

#Show the image, and only close it once a key has been pressed
cv.imshow("This image", img)
k = cv.waitKey(0)

if k == ord("s"):
    cv.imwrite("color-wheel.png", img)