#!/usr/bin/env python3
"""
Main script to run the Image Processor with various examples.
This script demonstrates different image processing techniques.
"""

from image_processor import ImageProcessor
import logging

def main():
    """Main function to demonstrate image processing capabilities."""
    
    # Initialize the image processor
    processor = ImageProcessor(input_folder="input", output_folder="output")
    
    # Example 1: Basic blurring and noise removal
    print("=== Example 1: Basic Blurring and Noise Removal ===")
    operations_1 = [
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (15, 15), 'sigma': 0}
        },
        {
            'name': 'noise_removal',
            'params': {'method': 'median', 'kernel_size': 5}
        }
    ]
    
    results_1 = processor.process_all_images(operations_1)
    print(f"Results: {results_1}")
    
    # Example 2: Thresholding and morphological operations
    print("\n=== Example 2: Thresholding and Morphological Operations ===")
    operations_2 = [
        {
            'name': 'threshold',
            'params': {'threshold_value': 127, 'threshold_type': 'binary'}
        },
        {
            'name': 'morphological',
            'params': {'operation': 'opening', 'kernel_size': (3, 3), 'iterations': 1}
        }
    ]
    
    results_2 = processor.process_all_images(operations_2)
    print(f"Results: {results_2}")
    
    # Example 3: Edge detection
    print("\n=== Example 3: Edge Detection ===")
    operations_3 = [
        {
            'name': 'edge_detection',
            'params': {'method': 'canny', 'low_threshold': 50, 'high_threshold': 150}
        }
    ]
    
    results_3 = processor.process_all_images(operations_3)
    print(f"Results: {results_3}")
    
    # Example 4: Color filters
    print("\n=== Example 4: Color Filters ===")
    operations_4 = [
        {
            'name': 'color_filter',
            'params': {'filter_type': 'sepia'}
        }
    ]
    
    results_4 = processor.process_all_images(operations_4)
    print(f"Results: {results_4}")
    
    # Example 5: Histogram equalization
    print("\n=== Example 5: Histogram Equalization ===")
    operations_5 = [
        {
            'name': 'histogram_equalization',
            'params': {}
        }
    ]
    
    results_5 = processor.process_all_images(operations_5)
    print(f"Results: {results_5}")
    
    # Example 6: Bilateral filtering (edge-preserving)
    print("\n=== Example 6: Bilateral Filtering ===")
    operations_6 = [
        {
            'name': 'bilateral_filter',
            'params': {'d': 9, 'sigma_color': 75, 'sigma_space': 75}
        }
    ]
    
    results_6 = processor.process_all_images(operations_6)
    print(f"Results: {results_6}")
    
    # Example 7: Complex pipeline (multiple operations)
    print("\n=== Example 7: Complex Pipeline ===")
    operations_7 = [
        {
            'name': 'noise_removal',
            'params': {'method': 'bilateral', 'd': 9, 'sigma_color': 75, 'sigma_space': 75}
        },
        {
            'name': 'histogram_equalization',
            'params': {}
        },
        {
            'name': 'edge_detection',
            'params': {'method': 'sobel', 'dx': 1, 'dy': 0}
        }
    ]
    
    results_7 = processor.process_all_images(operations_7)
    print(f"Results: {results_7}")
    
    # Example 8: Resize all images to a specific size
    print("\n=== Example 8: Resize to 800x600 ===")
    operations_8 = [
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (5, 5), 'sigma': 0}
        }
    ]
    
    results_8 = processor.process_all_images(operations_8, output_size=(800, 600))
    print(f"Results: {results_8}")

def demonstrate_single_image_processing():
    """Demonstrate processing a single image with custom operations."""
    
    processor = ImageProcessor(input_folder="input", output_folder="output")
    
    # Get the first image file
    image_files = processor.get_image_files()
    if not image_files:
        print("No images found in input folder!")
        return
    
    # Process the first image with custom operations
    image_path = image_files[0]
    print(f"\n=== Processing Single Image: {image_path.name} ===")
    
    # Custom operations for this specific image
    custom_operations = [
        {
            'name': 'color_filter',
            'params': {'filter_type': 'grayscale'}
        },
        {
            'name': 'adaptive_threshold',
            'params': {
                'adaptive_method': 'gaussian',
                'threshold_type': 'binary',
                'block_size': 11,
                'c': 2
            }
        },
        {
            'name': 'morphological',
            'params': {'operation': 'closing', 'kernel_size': (3, 3), 'iterations': 2}
        }
    ]
    
    success = processor.process_single_image(image_path, custom_operations)
    if success:
        print(f"Successfully processed {image_path.name}")
    else:
        print(f"Failed to process {image_path.name}")

def show_available_operations():
    """Show all available operations and their parameters."""
    
    print("\n=== Available Image Processing Operations ===")
    
    operations_info = {
        'gaussian_blur': {
            'description': 'Apply Gaussian blur',
            'params': {'kernel_size': '(15, 15)', 'sigma': '0'}
        },
        'median_blur': {
            'description': 'Apply median blur (good for salt and pepper noise)',
            'params': {'kernel_size': '5'}
        },
        'bilateral_filter': {
            'description': 'Apply bilateral filter (edge-preserving smoothing)',
            'params': {'d': '9', 'sigma_color': '75', 'sigma_space': '75'}
        },
        'threshold': {
            'description': 'Apply simple thresholding',
            'params': {'threshold_value': '127', 'threshold_type': 'binary', 'max_value': '255'}
        },
        'adaptive_threshold': {
            'description': 'Apply adaptive thresholding',
            'params': {'adaptive_method': 'gaussian', 'threshold_type': 'binary', 'block_size': '11', 'c': '2'}
        },
        'morphological': {
            'description': 'Apply morphological operations',
            'params': {'operation': 'erosion/dilation/opening/closing', 'kernel_size': '(3, 3)', 'iterations': '1'}
        },
        'noise_removal': {
            'description': 'Remove noise using various methods',
            'params': {'method': 'median/gaussian/bilateral', 'kernel_size': '5'}
        },
        'edge_detection': {
            'description': 'Detect edges in the image',
            'params': {'method': 'canny/sobel/laplacian', 'low_threshold': '50', 'high_threshold': '150'}
        },
        'histogram_equalization': {
            'description': 'Improve image contrast',
            'params': {}
        },
        'color_filter': {
            'description': 'Apply color filters',
            'params': {'filter_type': 'grayscale/sepia/invert'}
        }
    }
    
    for op_name, info in operations_info.items():
        print(f"\n{op_name}:")
        print(f"  Description: {info['description']}")
        print(f"  Parameters: {info['params']}")

if __name__ == "__main__":
    print("Image Processor Demo")
    print("===================")
    
    # Show available operations
    show_available_operations()
    
    # Run examples
    main()
    
    # Demonstrate single image processing
    demonstrate_single_image_processing()
    
    print("\n=== Processing Complete ===")
    print("Check the 'output' folder for processed images!") 