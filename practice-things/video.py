import numpy as np
import cv2 as cv

#grab capture and save to cap
cap = cv.VideoCapture(2)

#Grab pre-trained face tacking stuffs
face_classifier = cv.CascadeClassifier("haarcascade_frontalface_default.xml")

#Check if the camera is attached
if not cap.isOpened():
    print("Cannot open camera 3:")
    exit()

while True:
    #Capture frame by frame
    ret, frame = cap.read()

    #if frame is read correctly ret is true
    if not ret:
        print("Can't receive video, exiting")
        break

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    face = face_classifier.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40))

    # Draw rectangles around detected faces
    for (x, y, w, h) in faces:
        cv.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)


    cv.imshow('Face Detection', frame)

    if cv.waitKey(25) == ord('q'):
        break



cap.release()
cv.destroyAllWindows()


