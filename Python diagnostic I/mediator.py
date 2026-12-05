from ultralytics import YOLO

# 1. Используем модель для ДЕТЕКЦИИ (без -seg) и легкую версию 'n' (nano) для быстрого старта на CPU
model = YOLO("yolov8n.pt")

# 2. Запускаем обучение с параметрами, безопасными для Windows и CPU
if __name__ == '__main__':
    results = model.train(
        data=r"C:\Users\knyaz\OneDrive\Рабочий стол\Desktop_Shortcuts\FireCAD AI\Code\AI_practice\dataset\floor-plans-500-annotated-object-detection\versions\1\data.yaml",
        epochs=25,
        imgsz=640,
        batch=4,
        workers=0,
        project="floorplan_ai",
        name="exp1"
    )
