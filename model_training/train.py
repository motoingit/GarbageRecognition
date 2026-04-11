from ultralytics import YOLO

def main():
    print("Loading YOLOv8n base model...")
    model_path = r"e:\My_Projects\HardProjects\model_training\models\yolov8n.pt"
    model = YOLO(model_path) 

    print("Beginning Training on Intel Ultra Core 7 (CPU Optimizations enabled)...")
    results = model.train(
        data="e:/My_Projects/HardProjects/model_training/GARBAGE CLASSIFICATION/data.yaml",
        epochs=10,             # Drastically reduced for reasonable CPU timeframe
        imgsz=416,             # Reduced resolution speeds up calculation by 4x
        batch=4,               # Very low batch size to prevent memory choking
        device="cpu",          # Specific CPU directive 
        name="garbage_model_v1",
        workers=0,             # Must be 0 on Windows for ultralytics safety
        patience=5             # Early stopping if it learns fast
    )
    print("\n[SUCCESS] Training Complete!")
    print("Model saved safely to: runs/detect/garbage_model_v1/weights/best.pt")

if __name__ == "__main__":
    main()
