# Basic Object Tracker scaffold
# For Phase 1 we will just return the raw detections.
# For Phase 2 we will integrate DeepSORT or ByteTrack to maintain IDs across frames.

class Tracker:
    def __init__(self):
        self.active_tracks = []
        # In future, initialize ByteTrack here
        
    def update(self, detections):
        # Placeholder for byte track logic
        # format: track_id, class, bbox, confidence
        tracked_objects = []
        for i, det in enumerate(detections):
            tracked_objects.append({
                "track_id": i,
                "class": det["class"],
                "bbox": det["bbox"],
                "confidence": det["confidence"]
            })
            
        self.active_tracks = tracked_objects
        return tracked_objects
