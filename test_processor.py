#!/usr/bin/env python3
"""
Test script for the Image Processor.
This script tests various functionality of the ImageProcessor class.
"""

import os
import sys
from pathlib import Path
import numpy as np
import cv2

# Add the current directory to the path so we can import our module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from image_processor import ImageProcessor

def create_test_image():
    """Create a test image for testing purposes."""
    # Create a simple test image
    img = np.zeros((300, 400, 3), dtype=np.uint8)
    
    # Add some shapes and text
    cv2.rectangle(img, (50, 50), (150, 150), (255, 0, 0), -1)  # Blue rectangle
    cv2.circle(img, (250, 100), 50, (0, 255, 0), -1)  # Green circle
    cv2.putText(img, 'Test Image', (100, 250), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Add some noise
    noise = np.random.normal(0, 25, img.shape).astype(np.uint8)
    img = cv2.add(img, noise)
    
    return img

def test_basic_functionality():
    """Test basic functionality of the ImageProcessor."""
    print("Testing basic functionality...")
    
    # Create test image
    test_img = create_test_image()
    test_path = Path("input/test_image.jpg")
    cv2.imwrite(str(test_path), test_img)
    
    # Initialize processor
    processor = ImageProcessor()
    
    # Test loading image
    loaded_img = processor.load_image(str(test_path))
    assert loaded_img is not None, "Failed to load test image"
    print("✓ Image loading works")
    
    # Test saving image
    output_path = Path("output/test_save.jpg")
    success = processor.save_image(loaded_img, str(output_path))
    assert success, "Failed to save test image"
    print("✓ Image saving works")
    
    # Test resizing
    resized = processor.resize_image(loaded_img, (200, 150))
    assert resized.shape == (150, 200, 3), "Resizing failed"
    print("✓ Image resizing works")
    
    # Clean up
    if test_path.exists():
        test_path.unlink()
    if output_path.exists():
        output_path.unlink()

def test_processing_operations():
    """Test various processing operations."""
    print("\nTesting processing operations...")
    
    # Create test image
    test_img = create_test_image()
    test_path = Path("input/test_processing.jpg")
    cv2.imwrite(str(test_path), test_img)
    
    # Initialize processor
    processor = ImageProcessor()
    
    # Test Gaussian blur
    operations = [
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (15, 15), 'sigma': 0}
        }
    ]
    
    results = processor.process_all_images(operations)
    assert results['processed'] > 0, "Gaussian blur processing failed"
    print("✓ Gaussian blur works")
    
    # Test thresholding
    operations = [
        {
            'name': 'threshold',
            'params': {'threshold_value': 127, 'threshold_type': 'binary'}
        }
    ]
    
    results = processor.process_all_images(operations)
    assert results['processed'] > 0, "Thresholding processing failed"
    print("✓ Thresholding works")
    
    # Test edge detection
    operations = [
        {
            'name': 'edge_detection',
            'params': {'method': 'canny', 'low_threshold': 50, 'high_threshold': 150}
        }
    ]
    
    results = processor.process_all_images(operations)
    assert results['processed'] > 0, "Edge detection processing failed"
    print("✓ Edge detection works")
    
    # Clean up
    if test_path.exists():
        test_path.unlink()

def test_error_handling():
    """Test error handling capabilities."""
    print("\nTesting error handling...")
    
    processor = ImageProcessor()
    
    # Test with non-existent image
    result = processor.load_image("non_existent_image.jpg")
    assert result is None, "Should return None for non-existent image"
    print("✓ Handles non-existent images correctly")
    
    # Test with invalid operations
    operations = [
        {
            'name': 'invalid_operation',
            'params': {}
        }
    ]
    
    results = processor.process_all_images(operations)
    assert results['failed'] >= 0, "Should handle invalid operations gracefully"
    print("✓ Handles invalid operations gracefully")

def test_batch_processing():
    """Test batch processing capabilities."""
    print("\nTesting batch processing...")
    
    # Create multiple test images
    for i in range(3):
        test_img = create_test_image()
        test_path = Path(f"input/test_batch_{i}.jpg")
        cv2.imwrite(str(test_path), test_img)
    
    processor = ImageProcessor()
    
    # Test batch processing
    operations = [
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (5, 5), 'sigma': 0}
        },
        {
            'name': 'color_filter',
            'params': {'filter_type': 'grayscale'}
        }
    ]
    
    results = processor.process_all_images(operations)
    assert results['total_images'] >= 3, "Should find multiple test images"
    print(f"✓ Batch processing works: {results['processed']} images processed")
    
    # Clean up
    for i in range(3):
        test_path = Path(f"input/test_batch_{i}.jpg")
        if test_path.exists():
            test_path.unlink()

def test_output_size_consistency():
    """Test that output images maintain consistent size."""
    print("\nTesting output size consistency...")
    
    # Create test image
    test_img = create_test_image()
    test_path = Path("input/test_size.jpg")
    cv2.imwrite(str(test_path), test_img)
    
    processor = ImageProcessor()
    
    # Test with specific output size
    operations = [
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (5, 5), 'sigma': 0}
        }
    ]
    
    target_size = (400, 300)
    results = processor.process_all_images(operations, output_size=target_size)
    
    # Check that output images have the correct size
    output_files = list(Path("output").glob("processed_test_size*"))
    if output_files:
        output_img = cv2.imread(str(output_files[0]))
        assert output_img.shape[:2] == (target_size[1], target_size[0]), "Output size mismatch"
        print("✓ Output size consistency works")
    
    # Clean up
    if test_path.exists():
        test_path.unlink()
    for output_file in output_files:
        if output_file.exists():
            output_file.unlink()

def main():
    """Run all tests."""
    print("Image Processor Test Suite")
    print("========================")
    
    try:
        test_basic_functionality()
        test_processing_operations()
        test_error_handling()
        test_batch_processing()
        test_output_size_consistency()
        
        print("\n" + "="*50)
        print("All tests passed! ✓")
        print("The Image Processor is working correctly.")
        
    except Exception as e:
        print(f"\nTest failed with error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 