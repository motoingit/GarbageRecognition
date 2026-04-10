import cv2
import numpy as np
from ultralytics import YOLO

class GarbageDetector:
    def __init__(self, model_path='yolov8n.pt'):
        # For MVP, we load proper model if available, otherwise fallback to standard YOLOv8 nano
        # In production this will be the fine-tuned model
        print(f"Loading YOLO model from {model_path}...")
        self.model = YOLO(model_path)
        
        # Define classes we care about based on COCO or our custom names
        # Standard COCO: 0=person, 39=bottle, 41=cup, etc.
        # Custom model would have specific garbage classes (plastic, paper, etc.)
        self.target_classes = ['person', 'bottle', 'cup', 'plastic', 'garbage', 'metal', 'paper']

    def analyze_frame(self, frame):
        """
        Runs inference on a single BGR frame.
        Returns: detections, annotated_frame
        """
        results = self.model(frame, verbose=False)[0]
        
        detections = []
        for box in results.boxes:
            class_id = int(box.cls[0].item())
            class_name = self.model.names[class_id]
            confidence = float(box.conf[0].item())
            
            # For testing with standard YOLO, map anything remotely close to garbage
            if class_name in self.target_classes or confidence > 0.5:
                bbox = box.xyxy[0].tolist() # [x1, y1, x2, y2]
                detections.append({
                    "class": class_name,
                    "confidence": confidence,
                    "bbox": bbox
                })
        
        annotated_frame = results.plot()
        return detections, annotated_frame
