# Image Processor

A comprehensive Python image processing tool that implements various image processing techniques including blurring, thresholding, filtering, noise removal, and more.

## Features

- **Multiple Image Processing Techniques:**
  - Gaussian Blur
  - Median Blur
  - Bilateral Filtering
  - Thresholding (Simple and Adaptive)
  - Morphological Operations
  - Noise Removal
  - Edge Detection (Canny, Sobel, Laplacian)
  - Histogram Equalization
  - Color Filters (Grayscale, Sepia, Invert)

- **Batch Processing:** Process multiple images at once
- **Flexible Operations:** Chain multiple operations together
- **Size Consistency:** Maintain or resize images to specified dimensions
- **Error Handling:** Robust error handling and logging
- **Multiple Formats:** Supports JPG, JPEG, PNG, BMP, TIFF formats

## Installation

1. Clone or download the project files
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Quick Start

1. **Create input and output folders:**
   - The script will automatically create `input` and `output` folders
   - Place your images in the `input` folder

2. **Run the example:**
```bash
python example_usage.py
```

3. **Check results:**
   - Processed images will be saved in the `output` folder
   - Each processed image will have the prefix "processed_"

## Usage Examples

### Basic Usage

```python
from image_processor import ImageProcessor

# Initialize the processor
processor = ImageProcessor(input_folder="input", output_folder="output")

# Define operations
operations = [
    {
        'name': 'gaussian_blur',
        'params': {'kernel_size': (15, 15), 'sigma': 0}
    },
    {
        'name': 'noise_removal',
        'params': {'method': 'median', 'kernel_size': 5}
    }
]

# Process all images
results = processor.process_all_images(operations)
print(f"Processed {results['processed']} images successfully")
```

### Advanced Usage with Multiple Operations

```python
# Complex processing pipeline
operations = [
    # Step 1: Remove noise
    {
        'name': 'noise_removal',
        'params': {'method': 'bilateral', 'd': 9, 'sigma_color': 75, 'sigma_space': 75}
    },
    # Step 2: Apply blur
    {
        'name': 'gaussian_blur',
        'params': {'kernel_size': (5, 5), 'sigma': 0}
    },
    # Step 3: Enhance contrast
    {
        'name': 'histogram_equalization',
        'params': {}
    },
    # Step 4: Detect edges
    {
        'name': 'edge_detection',
        'params': {'method': 'canny', 'low_threshold': 50, 'high_threshold': 150}
    }
]

# Process with custom output size
results = processor.process_all_images(operations, output_size=(800, 600))
```

## Available Operations

### 1. Blurring Operations

**Gaussian Blur:**
```python
{
    'name': 'gaussian_blur',
    'params': {'kernel_size': (15, 15), 'sigma': 0}
}
```

**Median Blur:**
```python
{
    'name': 'median_blur',
    'params': {'kernel_size': 5}
}
```

**Bilateral Filter:**
```python
{
    'name': 'bilateral_filter',
    'params': {'d': 9, 'sigma_color': 75, 'sigma_space': 75}
}
```

### 2. Thresholding Operations

**Simple Threshold:**
```python
{
    'name': 'threshold',
    'params': {'threshold_value': 127, 'threshold_type': 'binary'}
}
```

**Adaptive Threshold:**
```python
{
    'name': 'adaptive_threshold',
    'params': {
        'adaptive_method': 'gaussian',
        'threshold_type': 'binary',
        'block_size': 11,
        'c': 2
    }
}
```

### 3. Morphological Operations

```python
{
    'name': 'morphological',
    'params': {
        'operation': 'erosion',  # or 'dilation', 'opening', 'closing'
        'kernel_size': (3, 3),
        'iterations': 1
    }
}
```

### 4. Noise Removal

```python
{
    'name': 'noise_removal',
    'params': {
        'method': 'median',  # or 'gaussian', 'bilateral'
        'kernel_size': 5
    }
}
```

### 5. Edge Detection

**Canny Edge Detection:**
```python
{
    'name': 'edge_detection',
    'params': {
        'method': 'canny',
        'low_threshold': 50,
        'high_threshold': 150
    }
}
```

**Sobel Edge Detection:**
```python
{
    'name': 'edge_detection',
    'params': {
        'method': 'sobel',
        'dx': 1,
        'dy': 0,
        'ksize': 3
    }
}
```

### 6. Histogram Equalization

```python
{
    'name': 'histogram_equalization',
    'params': {}
}
```

### 7. Color Filters

**Grayscale:**
```python
{
    'name': 'color_filter',
    'params': {'filter_type': 'grayscale'}
}
```

**Sepia:**
```python
{
    'name': 'color_filter',
    'params': {'filter_type': 'sepia'}
}
```

**Invert:**
```python
{
    'name': 'color_filter',
    'params': {'filter_type': 'invert'}
}
```

## File Structure

```
cv/
├── image_processor.py      # Main image processor class
├── main.py                # Comprehensive examples and demo
├── example_usage.py       # Simple usage examples
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── input/                # Place your images here
└── output/               # Processed images will be saved here
```

## Running the Examples

1. **Simple Examples:**
```bash
python example_usage.py
```

2. **Comprehensive Demo:**
```bash
python main.py
```

## Parameters Reference

### Threshold Types
- `binary`: Binary threshold
- `binary_inv`: Binary inverse threshold
- `trunc`: Truncated threshold
- `tozero`: To zero threshold
- `tozero_inv`: To zero inverse threshold

### Adaptive Methods
- `mean`: Mean adaptive threshold
- `gaussian`: Gaussian adaptive threshold

### Morphological Operations
- `erosion`: Erosion operation
- `dilation`: Dilation operation
- `opening`: Opening operation
- `closing`: Closing operation

### Noise Removal Methods
- `median`: Median blur (good for salt and pepper noise)
- `gaussian`: Gaussian blur
- `bilateral`: Bilateral filter (edge-preserving)

### Edge Detection Methods
- `canny`: Canny edge detection
- `sobel`: Sobel edge detection
- `laplacian`: Laplacian edge detection

### Color Filter Types
- `grayscale`: Convert to grayscale
- `sepia`: Apply sepia filter
- `invert`: Invert colors

## Error Handling

The processor includes comprehensive error handling:
- Invalid image files are skipped
- Processing errors are logged
- Results include success/failure counts
- Detailed error messages for debugging

## Performance Tips

1. **Batch Processing:** Process multiple images at once for better efficiency
2. **Operation Order:** Consider the order of operations (e.g., noise removal before edge detection)
3. **Kernel Sizes:** Larger kernel sizes provide stronger effects but take more time
4. **Output Size:** Specify output size to ensure consistent dimensions across all images

## Dependencies

- `opencv-python`: Computer vision library
- `numpy`: Numerical computing
- `Pillow`: Image processing (optional, for additional format support)

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to contribute by:
- Adding new image processing techniques
- Improving error handling
- Adding more examples
- Optimizing performance 