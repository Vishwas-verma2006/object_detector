import cv2
from ultralytics import YOLO

# capture video feed from camera
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

# install and load YOLO model
model = YOLO("yolov8n.pt")

# display video feed until the "x" key is pressed on the keyboard
while cv2.waitKey(1) != ord("x"):
    _, frame = cap.read()

    # send each frame to the model
    result = model(frame, verbose=False)

    # display the object detection results
    processed_feed = result[0].plot()
    cv2.imshow("my window", processed_feed)

    # [optional] display window in a specific location on the monitor
    #cv2.moveWindow("my window", 1800, 200)

cv2.waitKey(5000)
cap.release()
cv2.destroyAllWindows()