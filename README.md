# Lab Layout AI

AI-powered laboratory layout planning system using computer vision and large language models.

## Features

- **Free Space Detection**: Uses Detectron2 for segmentation and free space identification
- **AI-Assisted Placement**: Integrates Gemini 2.5 Flash for intelligent equipment placement
- **Visual Analysis**: Analyzes laboratory floorplans to suggest optimal equipment locations

## Setup

### Prerequisites
- Python 3.10+
- Git

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd lab_layout_ai
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Detectron2:
```bash
# Run the installation script
python setup_detectron2.py
# Or use the batch file
install_detectron2.bat
```

4. Configure API keys:
   - Get a Google API key from https://aistudio.google.com/app/apikey
   - Update the API key in `testing_gemini.ipynb`

## Usage

### Basic Detection (main.py)
```bash
python main.py
```

### Gemini AI Analysis
Open `testing_gemini.ipynb` in Jupyter/VS Code and run the cells to:
- Analyze floorplan images
- Detect free spaces
- Get AI suggestions for equipment placement

### Detectron2 Testing
Open `testing_detectron2.ipynb` for Detectron2 model experiments.

## Project Structure

```
lab_layout_ai/
├── detection/          # Detection models
│   ├── detectron2_model.py
│   ├── yolo_model.py
│   └── free_space.py
├── utils/             # Utility functions
│   ├── drawing.py
│   ├── geometry.py
│   └── pdf_tools.py
├── config.py          # Configuration
├── main.py           # Main application
├── testing_gemini.ipynb     # Gemini AI experiments
└── testing_detectron2.ipynb # Detectron2 experiments
```

## Technologies

- **Detectron2**: Instance segmentation
- **Google Gemini 2.5 Flash**: AI image analysis and generation
- **OpenCV**: Image processing
- **PyTorch**: Deep learning framework

## License

MIT
