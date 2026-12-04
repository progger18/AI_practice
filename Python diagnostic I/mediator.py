from ultralytics import YOLO

model = YOLO("")

results = model.train(
    data="dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=16,
    project="floorplan_ai",
    name="exp1"
)