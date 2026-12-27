import mediapipe as mp
import cv2

cap = cv2.VideoCapture(0);
if not cap.isOpened():
    print("Error: Cannot open Webcam")
    exit()

while True:
    ret, frame = cap.read();
    if not ret:
        print("Error cannot recieve frame exiting...")
        break

    cv2.imshow('Webcam Feed', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()