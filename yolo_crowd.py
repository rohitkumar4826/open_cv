import cv2
from ultralytics import YOLO

# Load YOLOv8 model
model = YOLO("yolov8n.pt")  # nano = fast, yolov8s.pt = more accurate

# Read image
image = cv2.imread("crowd4.jpg")

# Run detection
# results = model(image)
results = model(image, conf=0.3, iou=0.7)
people_count = 0

for result in results:
    boxes = result.boxes
    for box in boxes:
        cls = int(box.cls[0])
        if cls == 0:  # class 0 = person
            people_count += 1
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

# Show count
cv2.putText(
    image,
    f"People Count: {people_count}",
    (20, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 0, 255),
    2
)

print("Total People:", people_count)

cv2.imshow("Crowd Counting", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
