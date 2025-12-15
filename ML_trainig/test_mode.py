from ultralytics import YOLO
import cv2
import os

def test_inference(model_path, source=0):
    """
    Runs the trained model on a video source (0 for webcam, or a filename).
    """
    if not os.path.exists(model_path):
        print(f"Error: Model not found at {model_path}")
        return

    print(f"Loading model: {model_path}")
    model = YOLO(model_path)

    # Use the webcam (source=0) or a video file
    cap = cv2.VideoCapture(source)
    
    if not cap.isOpened():
        print("Error: Could not open video source.")
        return

    print("Press 'q' to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Run detection
        # conf=0.5 means we only show detections with >50% confidence
        results = model(frame, conf=0.5)

        # Visualize the results on the frame
        annotated_frame = results[0].plot()

        # Display the frame
        cv2.imshow("Scout Drone Vision Test", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    # Path to your trained model. 
    # Update this path after running the training script!
    # It will be something like: airbots_training/scout_model/weights/best.pt
    path_to_model = 'airbots_training/scout_model/weights/best.pt'
    
    # If you haven't trained yet, you can test with the standard model to see it working:
    # path_to_model = 'yolov8n.pt' 
    
    test_inference(path_to_model)