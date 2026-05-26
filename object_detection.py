import cv2
from ultralytics import YOLO

# Small and fast model
model = YOLO("yolov8n.pt")

# Open camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not opening")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Resize frame for speed
    small_frame = cv2.resize(frame, (320, 240))

    # Detect objects
    results = model(small_frame, verbose=False)

    # Draw results
    annotated_frame = results[0].plot()

    # Show output
    cv2.imshow("Detection", annotated_frame)

    # Quit
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
