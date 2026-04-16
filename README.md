# Road Sign Detection with Voice Alert

## Overview

This project implements a real-time road sign detection system using YOLOv8 (Ultralytics) with voice alerts. It detects road signs from a live camera feed and provides audio warnings to assist drivers.


## Features

* Real-time road sign detection
* Voice alerts using pyttsx3 (offline)
* GPU acceleration using CUDA
* YOLOv8-based object detection
* CSV logging of detected alerts


## System Requirements

* OS: Windows 10/11
* Python: 3.10 / 3.11
* GPU: NVIDIA RTX 3050 (recommended)
* CUDA: 11.8 / 12.1


## Installation

```bash
# Clone repository
git clone https://github.com/sandeep-1215/Road-Signboards-Detection-with-Alert.git
cd Road-Signboards-Detection-with-Alert

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install PyTorch (GPU)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Install dependencies
pip install -r requirements.txt
```


## Project Structure

```
road_sign_dashcam/
│
├── dataset/
│   ├── images/
│   ├── labels/
│   └── data.yaml
│
├── training/
│   └── train_model.py
│
├── inference/
│   └── realtime_dashcam.py
│
├── voice/
│   └── voice_alert.py
│
├── runs/
├── requirements.txt
└── README.md
```


##  Training the Model

```bash
python training/train_model.py
```


## Real-Time Detection

```bash
python inference/realtime_dashcam.py
```


## Dataset Format

YOLO format:

```
images/
labels/
```

Each label file contains:

```
<class_id> <x_center> <y_center> <width> <height>
```


##  Model Weights

* Trained weights are stored at:
  `runs/detect/road_sign_detection/weights/best.pt`

* Update this path inside:
  `inference/realtime_dashcam.py`


## Voice Alert System

* Uses `pyttsx3` (offline TTS)
* Works without internet
* Uses Windows SAPI5 engine


## Notes

* Ensure correct CUDA version for GPU
* If GPU is not available, training will run on CPU (slow)
* Modify dataset path in `data.yaml` if needed


## Author

Sandeep


## Summary

This project improves driving safety by detecting road signs in real time and providing instant voice alerts using deep learning and computer vision.