#!/usr/bin/env python3
"""
Custom Image Processor - Easy to use script for custom image processing pipelines.
Define your operations and run the processor on your images.
"""

from image_processor import ImageProcessor
import argparse

def create_custom_pipeline():
    """
    Define your custom image processing pipeline here.
    Modify this function to create your own processing operations.
    """
    
    # Example 1: Noise removal and enhancement
    noise_removal_pipeline = [
        {
            'name': 'noise_removal',
            'params': {'method': 'bilateral', 'd': 9, 'sigma_color': 75, 'sigma_space': 75}
        },
        {
            'name': 'histogram_equalization',
            'params': {}
        }
    ]
    
    # Example 2: Edge detection pipeline
    edge_detection_pipeline = [
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (5, 5), 'sigma': 0}
        },
        {
            'name': 'edge_detection',
            'params': {'method': 'canny', 'low_threshold': 50, 'high_threshold': 150}
        }
    ]
    
    # Example 3: Artistic effects pipeline
    artistic_pipeline = [
        {
            'name': 'color_filter',
            'params': {'filter_type': 'sepia'}
        },
        {
            'name': 'gaussian_blur',
            'params': {'kernel_size': (3, 3), 'sigma': 0}
        }
    ]
    
    # Example 4: Document processing pipeline
    document_pipeline = [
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
            'params': {'operation': 'closing', 'kernel_size': (3, 3), 'iterations': 1}
        }
    ]
    
    # Example 5: Medical image processing pipeline
    medical_pipeline = [
        {
            'name': 'noise_removal',
            'params': {'method': 'median', 'kernel_size': 5}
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
    
    return {
        'noise_removal': noise_removal_pipeline,
        'edge_detection': edge_detection_pipeline,
        'artistic': artistic_pipeline,
        'document': document_pipeline,
        'medical': medical_pipeline
    }

def process_with_pipeline(pipeline_name, input_folder="input", output_folder="output", output_size=None):
    """
    Process images using a predefined pipeline.
    
    Args:
        pipeline_name (str): Name of the pipeline to use
        input_folder (str): Input folder path
        output_folder (str): Output folder path
        output_size (tuple): Target output size (width, height)
    """
    
    # Get available pipelines
    pipelines = create_custom_pipeline()
    
    if pipeline_name not in pipelines:
        print(f"Pipeline '{pipeline_name}' not found. Available pipelines:")
        for name in pipelines.keys():
            print(f"  - {name}")
        return
    
    # Initialize processor
    processor = ImageProcessor(input_folder, output_folder)
    
    # Get the pipeline
    operations = pipelines[pipeline_name]
    
    print(f"Processing images with '{pipeline_name}' pipeline...")
    print(f"Operations: {[op['name'] for op in operations]}")
    
    # Process images
    results = processor.process_all_images(operations, output_size)
    
    print(f"\nProcessing complete!")
    print(f"Total images: {results['total_images']}")
    print(f"Successfully processed: {results['processed']}")
    print(f"Failed: {results['failed']}")
    
    if results['errors']:
        print("Errors:")
        for error in results['errors']:
            print(f"  - {error}")

def list_available_pipelines():
    """List all available processing pipelines."""
    pipelines = create_custom_pipeline()
    
    print("Available Processing Pipelines:")
    print("===============================")
    
    for name, operations in pipelines.items():
        print(f"\n{name.upper()} PIPELINE:")
        for i, op in enumerate(operations, 1):
            print(f"  {i}. {op['name']} - {op['params']}")

def main():
    """Main function to run the custom processor."""
    parser = argparse.ArgumentParser(description='Custom Image Processor')
    parser.add_argument('--pipeline', '-p', type=str, help='Pipeline name to use')
    parser.add_argument('--input', '-i', type=str, default='input', help='Input folder path')
    parser.add_argument('--output', '-o', type=str, default='output', help='Output folder path')
    parser.add_argument('--size', '-s', type=str, help='Output size (width,height) e.g., 800,600')
    parser.add_argument('--list', '-l', action='store_true', help='List available pipelines')
    
    args = parser.parse_args()
    
    if args.list:
        list_available_pipelines()
        return
    
    if not args.pipeline:
        print("Please specify a pipeline using --pipeline or -p")
        print("Use --list or -l to see available pipelines")
        return
    
    # Parse output size if provided
    output_size = None
    if args.size:
        try:
            width, height = map(int, args.size.split(','))
            output_size = (width, height)
        except ValueError:
            print("Invalid size format. Use width,height (e.g., 800,600)")
            return
    
    # Process images
    process_with_pipeline(args.pipeline, args.input, args.output, output_size)

if __name__ == "__main__":
    # If no command line arguments, show interactive menu
    import sys
    
    if len(sys.argv) == 1:
        print("Custom Image Processor")
        print("=====================")
        print()
        
        # List available pipelines
        list_available_pipelines()
        print()
        
        # Example usage
        print("Example Usage:")
        print("  python custom_processor.py --pipeline noise_removal")
        print("  python custom_processor.py --pipeline edge_detection --size 800,600")
        print("  python custom_processor.py --list")
        print()
        
        # Run a simple example
        print("Running example with 'noise_removal' pipeline...")
        process_with_pipeline('noise_removal')
    else:
        main() 