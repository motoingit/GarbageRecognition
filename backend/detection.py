import cv2
import numpy as np
from ultralytics import YOLO
import math
import traceback
import os

try:
    from tracker import Tracker
except ImportError:
    pass

class GarbageDetector:
    def __init__(self):
        # Centralized Model Directory Paths
        base_pt_path = r"e:\My_Projects\HardProjects\model_training\models\yolov8n.pt"
        print(f"Loading Base Human Model from {base_pt_path}...")
        self.human_model = YOLO(base_pt_path)
        
        best_pt_path = r"e:\My_Projects\HardProjects\model_training\models\garbage_v1.pt"
        print(f"Loading Specialized Garbage Model from {best_pt_path}...")
        
        # Fallback to YOLOv8n if garbage_v1.pt is deleted/moved for whatever reason
        if os.path.exists(best_pt_path):
            self.garbage_model = YOLO(best_pt_path)
        else:
            print("WARNING: Custom garbage_v1.pt not found! Falling back to yolov8n.pt for garbage detection")
            self.garbage_model = YOLO(base_pt_path)
            
        self.garbage_classes = ['biodegradable', 'cardboard', 'glass', 'metal', 'paper', 'plastic']
        
        try:
            self.tracker = Tracker()
        except:
            self.tracker = None
            
        self.person_history = {}
        
    def analyze_frame(self, frame):
        all_detections = []
        
        # 1. Sweep specifically for Humans
        human_results = self.human_model(frame, classes=[0], verbose=False)
        for r in human_results:
            for box in r.boxes:
                conf = float(box.conf[0])
                if conf < 0.5: continue
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                all_detections.append({
                    "class": "person",
                    "confidence": conf,
                    "bbox": [x1, y1, x2, y2]
                })
                
        # 2. Sweep specifically for Garbage using custom weights
        garbage_results = self.garbage_model(frame, verbose=False)
        for r in garbage_results:
            for box in r.boxes:
                conf = float(box.conf[0])
                # Lowered the confidence threshold drastically because a 10-epoch CPU model will rarely predict >40%
                if conf < 0.60: continue
                
                cls_id = int(box.cls[0])
                
                if hasattr(self.garbage_model, 'names') and len(self.garbage_model.names) == 6:
                    class_name = self.garbage_model.names[cls_id].lower()
                else:
                    class_name = r.names[cls_id]
                    if class_name == 'person': continue 
                    
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                all_detections.append({
                    "class": class_name,
                    "confidence": conf,
                    "bbox": [x1, y1, x2, y2]
                })

        return all_detections, frame.copy()
