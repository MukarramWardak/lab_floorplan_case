@echo off
echo Installing Detectron2 dependencies...
echo.

echo Step 1: Installing core dependencies...
python -m pip install -U pip setuptools wheel
python -m pip install pyyaml omegaconf hydra-core fvcore iopath cloudpickle timm

echo.
echo Step 2: Cloning Detectron2 (if needed)...
if not exist "detectron2" (
    git clone https://github.com/facebookresearch/detectron2
) else (
    echo Detectron2 directory already exists.
)

echo.
echo Step 3: Installing additional dependencies...
cd detectron2
python -m pip install -r requirements.txt
cd ..

echo.
echo ============================================================
echo Detectron2 setup complete!
echo.
echo Test the installation:
echo   python -c "import sys; sys.path.insert(0, './detectron2'); import detectron2; print('Success!')"
echo ============================================================
