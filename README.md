# Intelligent Object Detection and Tracking

A learning project to build a real-time computer vision system for object detection, multi-object tracking, counting, and trajectory analysis.

## Planned capabilities
- Detect common objects in images and video using YOLO.
- Track objects across frames using ByteTrack.
- Count objects crossing a configurable line.
- Estimate and visualise object trajectories.
- Benchmark inference time and FPS.
- Study performance under changes in lighting, distance, occlusion, and resolution.

## Setup (Windows PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt:
```bat
venv\Scripts\activate.bat
```

## First test
After installing dependencies:
```powershell
python src\detection.py
```

The first run downloads the small pretrained YOLO model automatically. Internet access is required for that download.

## Project structure
- `src/`: detection, tracking, counting, and trajectory code.
- `experiments/`: controlled robustness experiments.
- `datasets/`: local videos and images (not committed to Git).
- `results/`: generated metrics and graphs.
- `notebooks/`: exploratory analysis.

## Research discipline
Record the model name/version, confidence threshold, image size, video, hardware, lighting condition, object distance category, occlusion level, resolution, FPS, and inference time for each experiment. Do not claim accuracy improvements without a labelled evaluation dataset and a defined metric.

## Next steps
See `NEXT_STEPS.md` for the guided setup sequence.
