from ultralytics import YOLO

model = YOLO(r"runs\detect\floorplan_ai\exp1\weights\best.pt")

results = model.predict(
    source=r"C:\Users\knyaz\OneDrive\Рабочий стол\Desktop_Shortcuts\FireCAD AI\Code\AI_practice\check_dataset\check_on_parking.png",
    conf=0.25,
    save=True
)

for r in results:
    print(f"Найдено объектов: {len(r.boxes)}")
    for box in r.boxes:
        cls_id = int(box.cls[0])
        name = model.names[cls_id]
        conf = float(box.conf[0])
        coords = [round(x, 1) for x in box.xyxy[0].tolist()]
        print(f" - {name}: уверенность {conf:.2f}, координаты {coords}")