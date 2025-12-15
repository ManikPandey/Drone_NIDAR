import cv2
import os
import time

def collect_images():
    # Setup directories
    base_dir = "datasets/images/train"
    os.makedirs(base_dir, exist_ok=True)
    
    cap = cv2.VideoCapture(0)
    
    print("--- DATA COLLECTION MODE ---")
    print("1. Press 's' to save a 'survivor' image.")
    print("2. Press 'q' to quit.")
    print(f"Images will be saved to: {base_dir}")
    
    img_count = 0
    # Check existing files to avoid overwriting
    existing_files = [f for f in os.listdir(base_dir) if f.startswith("survivor_")]
    if existing_files:
        img_count = len(existing_files)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error reading webcam.")
            break

        # Display the live feed
        cv2.imshow("Data Collector", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            # Save the image
            filename = f"{base_dir}/survivor_{img_count:03d}.jpg"
            cv2.imwrite(filename, frame)
            print(f"Saved: {filename}")
            img_count += 1
            # Flash effect
            cv2.imshow("Data Collector", cv2.bitwise_not(frame))
            cv2.waitKey(50)

        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    collect_images()