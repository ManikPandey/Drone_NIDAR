Machine Learning Integration Guide: Scout Drone Vision

This directory contains the complete workflow for creating, training, and testing a custom AI model to detect survivors. This process is designed to be performed locally on a laptop using a webcam before deploying the final model to the Raspberry Pi 5.

1. Environment Setup

Before starting, install the required Python libraries for computer vision, AI training, and data labeling.
```python
pip install ultralytics opencv-python labelImg
```

2. The Training Workflow

Follow these steps sequentially to build your model.

Step 1: Data Collection

We need to capture images that look similar to what the drone will see.

Run the collection script:

```python
python3 collect_data.py
```

The webcam window will open.

Tip: Try to simulate a "top-down" drone view. Stand on a chair or hold the camera high.

Pose: Act like a survivor (lying down, waving hands).

Controls:

Press 's' to save a snapshot. Aim for 30-50 diverse images.

Press 'q' to quit.

Result: Images are automatically saved to datasets/images/train.

Step 2: Data Labeling (Using labelImg)

We must teach the computer where the survivor is in each picture using the labelImg tool.

Start the tool from your terminal:

labelImg


Critical Configuration:

In the left sidebar, look for the button under "Save". If it says PascalVOC, click it until it says YOLO. This is mandatory.

Directory Setup:

Click "Open Dir" -> Select ML_TRAINING/datasets/images/train.

Click "Change Save Dir" -> Select ML_TRAINING/datasets/labels/train.

Labeling Process:

Press 'w' to draw a box.

Draw a tight box around the person.

Type survivor as the label name.

Press Ctrl+S to save (this creates a .txt file).

Press 'd' to move to the next image.

Repeat for all images.

Step 3: Verify Configuration

Ensure a file named data.yaml exists in this folder with the following structure:

path:  ./datasets  # Root directory
train: images/train
val:   images/train # Using training set for validation for simplicity

# Classes
names:
  0: survivor


Step 4: Model Training

This step uses your laptop's CPU/GPU to learn from the data.

Run the training script:

python train_yolo.py


The process will take 10-20 minutes depending on your hardware.

Output: When finished, check the terminal for the path to the best model. It is typically found at:
airbots_training/scout_model/weights/best.pt

Step 5: Testing (Inference)

Verify the model works in real-time.
```
Open test_model.py.
```
Update the path_to_model variable (Line ~47) to point to your new best.pt file.

Run the test:
```python
python test_model.py
```

Success: If a box appears around you with the label "survivor", the model is ready.

3. Hardware Deployment (Phase 4)

Once the model is verified on the laptop, transfer it to the Scout Drone.

Transfer: Copy best.pt to the Raspberry Pi 5.

Location: Place it in the DRONE/RAZOR/vision/ directory.

Code Update: In survivor_detector.py on the Pi, update the initialization:

self.model = YOLO('vision/best.pt')
