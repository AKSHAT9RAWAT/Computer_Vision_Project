# Image Processor GUI Application

A user-friendly graphical interface for the Image Processor that allows you to process single images or entire datasets with various image processing techniques.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Add Your Images
- Place your images in the `input` folder
- Or use the "Browse Image" button in the GUI to load individual images

### 3. Run the GUI
```bash
python run_gui.py
```

## 📋 Features

### Single Image Processing
- **Load Images**: Browse for individual images or load from input folder
- **Real-time Preview**: See your image and processing results immediately
- **Multiple Operations**: Apply various image processing techniques
- **Parameter Control**: Adjust processing parameters for each operation
- **Save Results**: Save processed images to your desired location

### Batch Processing
- **Dataset Overview**: View information about all images in your dataset
- **Preset Operations**: Quick access to common processing pipelines
- **Custom Operations**: Apply any single operation to all images
- **Progress Tracking**: Monitor processing progress with progress bar
- **Background Processing**: Processing runs in background, GUI stays responsive

### Available Operations
- **Gaussian Blur**: Smooth images with configurable kernel size
- **Threshold**: Convert images to binary with adjustable threshold
- **Edge Detection**: Detect edges using Canny algorithm
- **Color Filters**: Convert to grayscale, sepia, or invert colors
- **Noise Removal**: Remove noise using bilateral filtering
- **Histogram Equalization**: Enhance image contrast
- **Morphological Operations**: Erosion, dilation, opening, closing
- **Adaptive Threshold**: Advanced thresholding for varying lighting

## 🎯 Usage Guide

### Single Image Processing

1. **Load an Image**:
   - Click "Browse Image" to select a file
   - Or click "Load from Input" to load the first image from your dataset

2. **Select Operation**:
   - Choose an operation from the dropdown menu
   - Adjust parameters as needed

3. **Apply Processing**:
   - Click "Apply Operation" to process the image
   - View results in the preview area

4. **Save Results**:
   - Click "Save Image" to save the processed image
   - Choose your desired location and format

### Batch Processing

1. **View Dataset**:
   - Switch to the "Batch Processing" tab
   - View information about your dataset

2. **Choose Processing**:
   - **Preset Operations**: Click buttons for common processing pipelines
   - **Custom Operations**: Select an operation and click "Run Custom Operation"

3. **Monitor Progress**:
   - Watch the progress bar during processing
   - Check the status bar for updates

### Processing Presets

- **Noise Removal**: Bilateral filtering + histogram equalization
- **Edge Detection**: Gaussian blur + Canny edge detection
- **Document Processing**: Grayscale + adaptive threshold
- **Artistic Effects**: Sepia filter + light blur

## 🖥️ GUI Layout

### Single Image Tab
- **Left Panel**: Image preview area
- **Right Panel**: Processing controls and parameters
- **Bottom**: Status bar with current status

### Batch Processing Tab
- **Left Panel**: Dataset information and file list
- **Right Panel**: Processing options and progress tracking

## ⚙️ Configuration

### Input/Output Folders
- Default input folder: `input/`
- Default output folder: `output/`
- Processed images are saved with "processed_" prefix

### Supported Formats
- **Input**: JPG, JPEG, PNG, BMP, TIFF, TIF
- **Output**: JPG, PNG (based on file extension)

## 🔧 Troubleshooting

### Common Issues

1. **"No images found in input folder"**
   - Add images to the `input` folder
   - Or use "Browse Image" to load individual files

2. **"Missing dependencies"**
   - Run: `pip install -r requirements.txt`
   - Make sure you have Python 3.6+ installed

3. **GUI doesn't start**
   - Check if tkinter is available: `python -c "import tkinter"`
   - On Linux, install: `sudo apt-get install python3-tk`

4. **Processing errors**
   - Check image file formats
   - Ensure images are not corrupted
   - Try with smaller images first

### Performance Tips

1. **For Large Datasets**:
   - Use batch processing for efficiency
   - Monitor progress bar during processing
   - Close other applications to free memory

2. **For Single Images**:
   - Use live preview to see results immediately
   - Experiment with different parameters
   - Save intermediate results if needed

## 📁 File Structure

```
cv/
├── simple_gui.py          # Main GUI application
├── run_gui.py            # GUI launcher with error checking
├── image_processor.py    # Core image processing engine
├── requirements.txt      # Python dependencies
├── GUI_README.md        # This file
├── input/               # Place your images here
└── output/              # Processed images saved here
```

## 🎨 Example Workflows

### 1. Single Image Enhancement
1. Load an image
2. Apply "Gaussian Blur" with kernel size 5,5
3. Apply "Histogram Equalization"
4. Save the enhanced image

### 2. Document Processing
1. Load a document image
2. Apply "Color Filter" (grayscale)
3. Apply "Threshold" with value 127
4. Save the processed document

### 3. Batch Noise Removal
1. Add images to input folder
2. Go to Batch Processing tab
3. Click "Noise Removal" preset
4. Wait for processing to complete
5. Check output folder for results

### 4. Edge Detection Pipeline
1. Load an image
2. Apply "Gaussian Blur" (kernel 5,5)
3. Apply "Edge Detection" (Canny)
4. Save the edge-detected image

## 🔄 Advanced Usage

### Custom Processing Pipelines
You can chain multiple operations by:
1. Applying one operation
2. Keeping the processed image loaded
3. Applying another operation
4. Repeating as needed

### Parameter Tuning
- **Kernel Sizes**: Larger values = stronger effects
- **Threshold Values**: 0-255, higher = more white pixels
- **Edge Detection**: Adjust low/high thresholds for sensitivity

### Batch Processing Tips
- Use presets for common tasks
- Custom operations apply to all images
- Progress bar shows completion status
- Check output folder for results

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Ensure all dependencies are installed
3. Try with a simple test image first
4. Check the console output for error messages

## 🚀 Future Enhancements

Potential improvements:
- More processing operations
- Custom parameter presets
- Image comparison tools
- Batch operation chaining
- Export processing logs
- Advanced preview options

---

**Happy Image Processing!** 🎨✨ 