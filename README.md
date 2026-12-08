# Object Detector

A simple real-time object-detection project built with **Ultralytics YOLOv8** and **OpenCV**. It detects and labels common objects in a still image or in live video from a webcam.

## Features

- Detect objects in an image using the pretrained YOLOv8n model.
- Detect objects frame-by-frame from a webcam feed.
- Display detected objects with bounding boxes and class labels.

## Requirements

- Python
- `ultralytics`
- `opencv-python`

Install the Python packages with:

```bash
python -m pip install ultralytics opencv-python
```

Ultralytics downloads `yolov8n.pt` automatically the first time the scripts load the model, so an internet connection is needed on the first run.

## Image detection

Place the image `demo4.jpg` in the project directory, then run:

```bash
python ob2.py
```

The script reads `demo4.jpg`, runs YOLO detection, and displays the annotated image in an OpenCV window. The window closes after the configured wait period.
Also demo images is here demo1.jpg, demo2.jpg and etc

## Webcam detection

Run:

```bash
python ob_detect.py
```

The script opens camera index `0` and displays live detections. Press **x** in the OpenCV window to stop detection and release the camera.

The webcam script currently selects OpenCV's `CAP_AVFOUNDATION` backend, intended for macOS. If you are using another operating system, change `cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)` to `cv2.VideoCapture(0)` or use the backend appropriate for your system.

## Project files

- `ob2.py` — object detection on the `demo4.jpg` image.
- `ob_detect.py` — live webcam object detection.
