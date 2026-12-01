from ultralytics import YOLO

# Load pretrained YOLO model
model = YOLO("yolo11n.pt")

# Test image
image_path = "test.jpg"

# Run detection
results = model(image_path)

# Display results
for result in results:

    print("\nDetected Objects:")

    if result.boxes is not None:

        for box in result.boxes:

            class_id = int(box.cls[0])

            confidence = float(box.conf[0])

            class_name = result.names[class_id]

            print(
                f"{class_name} - "
                f"{confidence:.2f}"
            )

    else:

        print("No objects detected.")
        