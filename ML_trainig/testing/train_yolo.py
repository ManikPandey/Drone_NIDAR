from ultralytics import YOLO
import os

def train_model():
    # 1. Load the model
    # We use 'yolov8n.pt' (Nano) because it's small and fast for Raspberry Pi.
    # If your laptop has a good GPU, this will be fast. If CPU only, it will take time.
    print("Loading YOLOv8-Nano model...")
    model = YOLO('yolov8n.pt') 

    # 2. Train the model
    print("Starting training...")
    # epochs=50 is a good starting point.
    # imgsz=640 is standard resolution.
    results = model.train(
        data='data.yaml', 
        epochs=50, 
        imgsz=640,
        project='airbots_training',
        name='scout_model'
    )
    
    print("Training complete!")
    print(f"Best model saved at: {results.save_dir}/weights/best.pt")

    # 3. Export for Raspberry Pi (Optional but recommended check)
    # We export to ONNX format which runs efficiently on Pi CPU.
    print("Exporting to ONNX for Raspberry Pi...")
    model.export(format='onnx')

if __name__ == '__main__':
    # Ensure we are in the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    train_model()