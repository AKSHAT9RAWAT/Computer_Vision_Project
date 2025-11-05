#!/usr/bin/env python3
"""
Simple example showing how to use the ImageProcessor class.
Place your images in the 'input' folder and run this script.
"""

from image_processor import ImageProcessor

def simple_example():
    """Simple example of image processing."""
    
    # Initialize the processor
    processor = ImageProcessor()
    
    # Define operations to apply
    operations = [
        # Step 1: Remove noise
        {
            'name': 'noise_removal',
            'params': {'method': 'bilateral', 'd': 9, 'sigma_color': 75, 'sigma_space': 75}
        },
        # Step 2: Apply Gaussian blur
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (5, 5), 'sigma': 0}
        },
        # Step 3: Enhance contrast
        {
            'name': 'histogram_equalization',
            'params': {}
        }
    ]
    
    # Process all images
    print("Processing images...")
    results = processor.process_all_images(operations)
    
    print(f"Processing complete!")
    print(f"Total images: {results['total_images']}")
    print(f"Successfully processed: {results['processed']}")
    print(f"Failed: {results['failed']}")
    
    if results['errors']:
        print("Errors:")
        for error in results['errors']:
            print(f"  - {error}")

def threshold_example():
    """Example of thresholding operations."""
    
    processor = ImageProcessor()
    
    operations = [
        # Convert to grayscale and apply threshold
        {
            'name': 'threshold',
            'params': {'threshold_value': 127, 'threshold_type': 'binary'}
        },
        # Clean up with morphological operations
        {
            'name': 'morphological',
            'params': {'operation': 'opening', 'kernel_size': (3, 3), 'iterations': 1}
        }
    ]
    
    print("Applying thresholding operations...")
    results = processor.process_all_images(operations)
    print(f"Thresholding complete: {results['processed']} images processed")

def edge_detection_example():
    """Example of edge detection."""
    
    processor = ImageProcessor()
    
    operations = [
        # Detect edges using Canny
        {
            'name': 'edge_detection',
            'params': {'method': 'canny', 'low_threshold': 50, 'high_threshold': 150}
        }
    ]
    
    print("Applying edge detection...")
    results = processor.process_all_images(operations)
    print(f"Edge detection complete: {results['processed']} images processed")

if __name__ == "__main__":
    print("Image Processor - Simple Examples")
    print("=================================")
    
    # Run examples
    simple_example()
    print("\n" + "="*50 + "\n")
    
    threshold_example()
    print("\n" + "="*50 + "\n")
    
    edge_detection_example()
    
    print("\nCheck the 'output' folder for processed images!") 