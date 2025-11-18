"""
Setup script to install Detectron2 from source (Colab-style installation)
Run this script with: python setup_detectron2.py
"""

import sys
import os
import subprocess
import distutils.core

def run_command(cmd):
    """Run a command and print output."""
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
    return result.returncode

# Step 1: Install pyyaml (use newer version compatible with Python 3.10+)
print("Step 1: Installing pyyaml...")
run_command("python -m pip install pyyaml>=5.4")

# Step 2: Clone detectron2 repository
print("\nStep 2: Cloning Detectron2 repository...")
if os.path.exists("./detectron2"):
    print("Detectron2 directory already exists, skipping clone...")
else:
    run_command("git clone https://github.com/facebookresearch/detectron2")

# Step 3: Install dependencies
print("\nStep 3: Installing Detectron2 dependencies...")
# First install common missing dependencies
common_deps = ["fvcore", "iopath", "omegaconf", "hydra-core", "timm", "cloudpickle"]
for dep in common_deps:
    run_command(f"python -m pip install {dep}")

dist = distutils.core.run_setup("./detectron2/setup.py")
deps = ' '.join([f"'{x}'" for x in dist.install_requires])
if deps.strip():
    run_command(f"python -m pip install {deps}")

# Step 4: Add to Python path
print("\nStep 4: Adding Detectron2 to Python path...")
detectron2_path = os.path.abspath('./detectron2')
sys.path.insert(0, detectron2_path)

print("\n" + "="*60)
print("✅ Detectron2 setup complete!")
print(f"Detectron2 path: {detectron2_path}")
print("\nNote: This installation method doesn't include compiled operators.")
print("For full functionality, consider building from source with:")
print("  cd detectron2")
print("  python -m pip install -e .")
print("="*60)

# Test import
try:
    import detectron2
    print(f"\n✅ Successfully imported detectron2 from: {detectron2.__file__}")
except ImportError as e:
    print(f"\n❌ Failed to import detectron2: {e}")
