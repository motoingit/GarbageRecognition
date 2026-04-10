import cv2
import requests
import time
from detection import GarbageDetector

def main():
    print("Initializing Laptop Camera...")
    cap = cv2.VideoCapture(0)  # '0' is the default laptop webcam
    
    if not cap.isOpened():
        print("Error: Could not open laptop camera.")
        return

    # Initialize YOLO Detector
    detector = GarbageDetector()
    
    # Track the last time we sent an alert to avoid flooding the API
    last_alert_time = 0
    COOLDOWN_SECONDS = 5

    print("Camera active. Press 'q' to quit.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        # Analyze the frame
        detections, annotated_frame = detector.analyze_frame(frame)
        
        # Check if we detected any garbage (simulated by finding our target classes)
        # Even finding a "person" will trigger for this MVP test
        if len(detections) > 0:
            current_time = time.time()
            if current_time - last_alert_time > COOLDOWN_SECONDS:
                print(f"Triggering Alert! Detected: {[d['class'] for d in detections]}")
                
                # Send the POST request to our FastAPI backend
                try:
                    payload = {
                        "event_type": "garbage",
                        "location": {
                            "lat": 37.7749, # Mock lat
                            "lng": -122.4194 # Mock lng
                        },
                        "confidence": float(detections[0]['confidence']),
                        "image_url": "http://localhost:8000/images/live_capture.jpg", # Placeholder
                        "classes_detected": [d['class'] for d in detections]
                    }
                    requests.post("http://localhost:8000/api/events", json=payload)
                    last_alert_time = current_time
                    print("Alert sent to Dashboard successfully!")
                except Exception as e:
                    print(f"Failed to send alert: {e}")

        # Display the live feed with bounding boxes
        cv2.imshow("Laptop Camera - Garbage Detection", annotated_frame)
        
        # Quit if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
