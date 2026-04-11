import cv2
import math
import traceback
from detection import GarbageDetector
from tracker import Tracker

def calculate_distance(bbox1, bbox2):
    cx1 = (bbox1[0] + bbox1[2]) / 2
    cy1 = (bbox1[1] + bbox1[3]) / 2
    cx2 = (bbox2[0] + bbox2[2]) / 2
    cy2 = (bbox2[1] + bbox2[3]) / 2
    return math.sqrt((cx1 - cx2)**2 + (cy1 - cy2)**2)

def main():
    # -------------------------------------------------------------
    # 1. Download any MP4 garbage test video from the internet
    # 2. Put it in the backend folder
    # 3. Change this filename to match your downloaded video's name
    # -------------------------------------------------------------
    VIDEO_PATH = "test.mp4" 
    
    print(f"Loading Test Video: {VIDEO_PATH} ...")
    cap = cv2.VideoCapture(VIDEO_PATH)

    if not cap.isOpened():
        print(f"Error: Could not open video file {VIDEO_PATH}. Make sure it is in the backend/ folder!")
        return

    detector = GarbageDetector()
    tracker = Tracker()
    known_garbage_ids = set()

    print("Video active. Press 'q' to quit.")
    
    while cap.isOpened():
        try:
            ret, frame = cap.read()
            if not ret:
                print("End of video reached.")
                break
                
            # Resize frame heavily if it's 4k or 1080p to prevent immediate laptop lag
            frame = cv2.resize(frame, (1024, 768))

            # Run double-barrel AI
            detections, annotated_frame = detector.analyze_frame(frame)
            tracked_objects = tracker.update(detections, frame)
            
            people = [obj for obj in tracked_objects if obj["class"] == "person"]
            garbages = [obj for obj in tracked_objects if obj["class"] != "person"]
            
            # --- GARBAGE CLUSTERING HEURISTIC ---
            if len(garbages) >= 4:
                min_x = int(min([g["bbox"][0] for g in garbages]))
                min_y = int(min([g["bbox"][1] for g in garbages]))
                max_x = int(max([g["bbox"][2] for g in garbages]))
                max_y = int(max([g["bbox"][3] for g in garbages]))
                
                cv2.rectangle(annotated_frame, (min_x, min_y), (max_x, max_y), (0, 165, 255), 4) # Orange Box
                cv2.putText(annotated_frame, "[GARBAGE PILE]", (min_x, min_y - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 3)
            
            # SPAWNING PROXIMITY HEURISTIC (LITTERING):
            for g in garbages:
                g_id = g["track_id"]
                if g_id not in known_garbage_ids:
                    for p in people:
                        dist = calculate_distance(g["bbox"], p["bbox"])
                        if dist < 300: 
                            print(f"[TEST ALARAM] Person {p['track_id']} dropped garbage {g_id}!")
                    known_garbage_ids.add(g_id)

            for obj in tracked_objects:
                x1, y1, x2, y2 = obj["bbox"]
                label = f"{obj['class']} (ID:{obj['track_id']})"
                color = (0, 0, 255) if obj["class"] == "person" else (0, 255, 0)
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(annotated_frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

            cv2.imshow("Offline MP4 Test AI Tool", annotated_frame)
            
            # Wait 30ms to simulate standard 30fps video speed so it doesn't fast-forward
            if cv2.waitKey(30) & 0xFF == ord('q'):
                break

        except Exception as e:
            print(f"Frame processing error: {e}")
            traceback.print_exc()

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
