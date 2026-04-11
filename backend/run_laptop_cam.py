import cv2
import requests
import time
import math
import traceback
from detection import GarbageDetector
from tracker import Tracker

def calculate_distance(bbox1, bbox2):
    # center
    cx1 = (bbox1[0] + bbox1[2]) / 2
    cy1 = (bbox1[1] + bbox1[3]) / 2
    cx2 = (bbox2[0] + bbox2[2]) / 2
    cy2 = (bbox2[1] + bbox2[3]) / 2
    return math.sqrt((cx1 - cx2)**2 + (cy1 - cy2)**2)

def main():
    print("Initialising Laptop Camera with DeepSORT and Heuristics...")
    cap = cv2.VideoCapture(0)
    
    # Setting to standard definition (640x480) heavily stops video lag while CPU is busy training
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    if not cap.isOpened():
        print("Error: Could not open laptop camera.")
        return

    detector = GarbageDetector()
    tracker = Tracker()
    
    last_alert_time = 0
    COOLDOWN_SECONDS = 5
    
    # Track the active garbage pieces we ALREADY know about to avoid repeated "spawn" triggers
    known_garbage_ids = set()

    print("Camera active. Press 'q' to quit.")
    frame_count = 0
    while True:
        try:
            ret, frame = cap.read()
            if not ret:
                break
                
            frame_count += 1
            # Skip every alternate frame to double the FPS while background training is eating CPU
            if frame_count % 2 == 0:
                continue
                
            # Get raw YOLO detections
            detections, annotated_frame = detector.analyze_frame(frame)
            
            # Pass to DeepSORT tracker
            tracked_objects = tracker.update(detections, frame)
            
            people = [obj for obj in tracked_objects if obj["class"] == "person"]
            garbages = [obj for obj in tracked_objects if obj["class"] != "person"]
            
            is_littering = False
            littering_evidence = []
            
            # --- GARBAGE CLUSTERING HEURISTIC ---
            is_pile = False
            if len(garbages) >= 4:
                # Create a master bounding box encompassing all pieces
                min_x = int(min([g["bbox"][0] for g in garbages]))
                min_y = int(min([g["bbox"][1] for g in garbages]))
                max_x = int(max([g["bbox"][2] for g in garbages]))
                max_y = int(max([g["bbox"][3] for g in garbages]))
                
                cv2.rectangle(annotated_frame, (min_x, min_y), (max_x, max_y), (0, 165, 255), 4) # Orange Box
                cv2.putText(annotated_frame, "[GARBAGE PILE]", (min_x, min_y - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 3)
                is_pile = True
            
            # SPAWNING PROXIMITY HEURISTIC:
            for g in garbages:
                g_id = g["track_id"]
                if g_id not in known_garbage_ids:
                    # This is newly spawned garbage!
                    for p in people:
                        dist = calculate_distance(g["bbox"], p["bbox"])
                        if dist < 300: # Threshold radius in pixels
                            print(f"[VIOLATION] Person {p['track_id']} dropped garbage {g_id}!")
                            is_littering = True
                            littering_evidence.append(g["class"])
                    known_garbage_ids.add(g_id)

            # Draw tracked bounding boxes
            for obj in tracked_objects:
                x1, y1, x2, y2 = obj["bbox"]
                label = f"{obj['class']} (ID:{obj['track_id']})"
                color = (0, 0, 255) if obj["class"] == "person" else (0, 255, 0)
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(annotated_frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

            # Send Alert API Logic
            current_time = time.time()
            if (is_pile or is_littering or len(garbages) > 0) and (current_time - last_alert_time > 5):
                if is_pile:
                    event_type = "garbage_pile"
                    classes_to_send = list(set([g["class"] for g in garbages]))
                elif is_littering:
                    event_type = "littering"
                    classes_to_send = littering_evidence
                else:
                    event_type = "garbage"
                    classes_to_send = [g["class"] for g in garbages]
                
                print(f"Triggering {event_type.upper()} Alert! Detected: {classes_to_send}")
                try:
                    payload = {
                        "event_type": event_type,
                        "location": {"lat": 37.7749, "lng": -122.4194},
                        "confidence": 0.95, # Mock high confidence for tracker confirmation
                        "image_url": f"http://localhost:8000/images/{event_type}.jpg",
                        "classes_detected": classes_to_send
                    }
                    requests.post("http://localhost:8000/api/events", json=payload, timeout=2)
                    last_alert_time = current_time
                    print("Alert sent to Dashboard successfully!")
                except Exception as e:
                    print(f"Failed to send alert (Server might be off): {e}")

            cv2.imshow("Laptop Camera Tracking", annotated_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        except Exception as e:
            print(f"Frame processing error: {e}")
            traceback.print_exc()
            time.sleep(1) # Prevent infinite crash loop

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
