# Next Steps — Stage 1

1. Download and extract this ZIP.
2. Open the extracted `Intelligent-Object-Detection-Tracking` folder in VS Code (`File > Open Folder`).
3. Open the VS Code terminal (`Terminal > New Terminal`).
4. Create and activate a virtual environment:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell activation is blocked, use Command Prompt and run `venv\Scripts\activate.bat`.

5. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Check the installation:

   ```powershell
   python --version
   python -c "import torch, cv2, numpy; from ultralytics import YOLO; print('PyTorch:', torch.__version__); print('OpenCV:', cv2.__version__); print('CUDA available:', torch.cuda.is_available()); print('Setup OK')"
   ```

7. Run the starter detector:

   ```powershell
   python src\detection.py
   ```

8. When it works, initialise Git and make the first commit:

   ```powershell
   git init
   git add .
   git commit -m "Initial project structure and YOLO detection starter"
   ```

Do not upload `venv/`, datasets, or model weight files to GitHub. The `.gitignore` already excludes them.

## Important
- Use Python 3.10 or 3.11 if you have a choice; if an installation fails, send the complete terminal error before changing versions.
- A CPU-only installation can run the starter, though it may be slower. CUDA availability depends on compatible NVIDIA hardware, drivers, and PyTorch build.
- The starter uses a small pretrained model for an initial smoke test. We will add video input, tracking, counting, and research experiments in later stages.
