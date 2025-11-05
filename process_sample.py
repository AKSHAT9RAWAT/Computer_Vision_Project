#!/usr/bin/env python3
"""
Process a sample image to demonstrate different effects for documentation.
"""

from image_processor import ImageProcessor
import cv2
from pathlib import Path

def process_sample_images():
    """Process a sample image with different effects."""
    
    # Initialize processor
    processor = ImageProcessor()
    
    # Get the first image from the dataset
    image_files = processor.get_image_files()
    if not image_files:
        print("No images found in input folder!")
        return
    
    sample_image_path = image_files[0]  # Use first image
    print(f"Processing sample image: {sample_image_path.name}")
    
    # Load the original image
    original_image = processor.load_image(str(sample_image_path))
    if original_image is None:
        print("Failed to load sample image!")
        return
    
    # Create output directory for sample results
    sample_output_dir = Path("sample_output")
    sample_output_dir.mkdir(exist_ok=True)
    
    # Save original image
    cv2.imwrite(str(sample_output_dir / "01_original.jpg"), original_image)
    print("Saved: 01_original.jpg")
    
    # 1. Gaussian Blur
    blurred = processor.apply_gaussian_blur(original_image, (15, 15), 0)
    cv2.imwrite(str(sample_output_dir / "02_gaussian_blur.jpg"), blurred)
    print("Saved: 02_gaussian_blur.jpg")
    
    # 2. Edge Detection
    edges = processor.apply_edge_detection(original_image, 'canny', low_threshold=50, high_threshold=150)
    cv2.imwrite(str(sample_output_dir / "03_edge_detection.jpg"), edges)
    print("Saved: 03_edge_detection.jpg")
    
    # 3. Grayscale
    grayscale = processor.apply_color_filter(original_image, 'grayscale')
    cv2.imwrite(str(sample_output_dir / "04_grayscale.jpg"), grayscale)
    print("Saved: 04_grayscale.jpg")
    
    # 4. Threshold
    threshold = processor.apply_threshold(grayscale, 127, 255, 'binary')
    cv2.imwrite(str(sample_output_dir / "05_threshold.jpg"), threshold)
    print("Saved: 05_threshold.jpg")
    
    # 5. Sepia Effect
    sepia = processor.apply_color_filter(original_image, 'sepia')
    cv2.imwrite(str(sample_output_dir / "06_sepia.jpg"), sepia)
    print("Saved: 06_sepia.jpg")
    
    # 6. Noise Removal (Bilateral Filter)
    denoised = processor.apply_bilateral_filter(original_image, 9, 75, 75)
    cv2.imwrite(str(sample_output_dir / "07_noise_removal.jpg"), denoised)
    print("Saved: 07_noise_removal.jpg")
    
    # 7. Histogram Equalization
    equalized = processor.apply_histogram_equalization(grayscale)
    cv2.imwrite(str(sample_output_dir / "08_histogram_equalization.jpg"), equalized)
    print("Saved: 08_histogram_equalization.jpg")
    
    # 8. Invert Colors
    inverted = processor.apply_color_filter(original_image, 'invert')
    cv2.imwrite(str(sample_output_dir / "09_inverted.jpg"), inverted)
    print("Saved: 09_inverted.jpg")
    
    print(f"\nAll sample images saved to: {sample_output_dir}")
    print("These images can be used in the documentation.")

if __name__ == "__main__":
    process_sample_images() 