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
    
    # Try to force 720p HD resolution for much clearer camera output
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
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
    while True:
        try:
            ret, frame = cap.read()
            if not ret:
                break
                
            # Get raw YOLO detections
            detections, annotated_frame = detector.analyze_frame(frame)
            
            # Pass to DeepSORT tracker
            tracked_objects = tracker.update(detections, frame)
            
            people = [obj for obj in tracked_objects if obj["class"] == "person"]
            garbages = [obj for obj in tracked_objects if obj["class"] != "person"]
            
            is_littering = False
            littering_evidence = []
            
            # SPAWNING PROXIMITY HEURISTIC:
            for g in garbages:
                g_id = g["track_id"]
                if g_id not in known_garbage_ids:
                    # This is newly spawned garbage!
                    # Was it near a person?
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
            if (is_littering or len(garbages) > 0) and (current_time - last_alert_time > COOLDOWN_SECONDS):
                event_type = "littering" if is_littering else "garbage"
                classes_to_send = littering_evidence if is_littering else [g["class"] for g in garbages]
                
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
