from ultralytics import YOLO
import os

model = YOLO("yolo26n.pt")

image_path = "avengers.jpg"

print("Image exists:", os.path.exists(image_path))
print("Image path:", os.path.abspath(image_path))

results = model(image_path, conf=0.25, save=True)


# STEP 4: Extract information about detected objects
for result in results:

    for box in result.boxes:

        # Get the object's class ID
        class_id = int(box.cls[0])

        # Convert the class ID into an object name
        object_name = model.names[class_id]

        # Get the confidence score
        confidence = float(box.conf[0])

        # Get bounding box coordinates
        coordinates = box.xyxy[0].tolist()

        # Display detection information
        print("--------------------------------")
        print("Object:", object_name)
        print("Confidence:", round(confidence, 3))
        print("Coordinates:", coordinates)

print("--------------------------------")
print("Object detection completed!")