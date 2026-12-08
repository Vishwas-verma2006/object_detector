import cv2
from ultralytics import YOLO

# install and load YOLO model
model = YOLO("yolov8n.pt")

# send a demo image to the model
photo = cv2.imread("demo4.jpg")
detection_result = model(photo)

# display the detection results
processed_image = detection_result[0].plot()
cv2.imshow("my window", processed_image)

# [optional] display window in a specific location on the monitor
#cv2.moveWindow("my window", 1800, 200)

cv2.waitKey(9000) # display window for 5 seconds
cv2.destroyAllWindows()