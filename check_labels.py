from ultralytics import YOLO

model = YOLO("best.pt")

print("Class Labels:")
print(model.names)
