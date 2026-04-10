from ultralytics import YOLO

def main():
    # Load YOLOv8 nano model (pre-trained on COCO)
    model = YOLO("yolov8n.pt") 

    # Begin fine-tuning on our custom garbage/litter dataset
    results = model.train(
        data="dataset.yaml",   # Path to dataset definitions
        epochs=50,             # Number of training epochs
        imgsz=640,             # Image size
        batch=16,              # Batch size
        device="cpu",          # Use "0" or "cpu"
        name="garbage_model"   # output directory name
    )
    print("Training Complete. Model saved to runs/detect/garbage_model/weights/best.pt")

if __name__ == "__main__":
    main()
