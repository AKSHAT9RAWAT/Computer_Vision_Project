#!/usr/bin/env python3
"""
Launcher script for the Image Processor GUI
"""

import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if all required dependencies are available."""
    missing_deps = []
    
    try:
        import cv2
    except ImportError:
        missing_deps.append("opencv-python")
    
    try:
        import numpy
    except ImportError:
        missing_deps.append("numpy")
    
    try:
        from PIL import Image, ImageTk
    except ImportError:
        missing_deps.append("Pillow")
    
    try:
        import tkinter
    except ImportError:
        missing_deps.append("tkinter (usually comes with Python)")
    
    if missing_deps:
        print("Missing dependencies:")
        for dep in missing_deps:
            print(f"  - {dep}")
        print("\nPlease install missing dependencies using:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def check_folders():
    """Check if input and output folders exist."""
    input_folder = Path("input")
    output_folder = Path("output")
    
    if not input_folder.exists():
        print("Creating input folder...")
        input_folder.mkdir(exist_ok=True)
    
    if not output_folder.exists():
        print("Creating output folder...")
        output_folder.mkdir(exist_ok=True)
    
    # Check if there are images in input folder
    image_files = list(input_folder.glob("*.jpg")) + list(input_folder.glob("*.jpeg")) + \
                  list(input_folder.glob("*.png")) + list(input_folder.glob("*.bmp")) + \
                  list(input_folder.glob("*.tiff")) + list(input_folder.glob("*.tif"))
    
    if not image_files:
        print("Warning: No images found in input folder!")
        print("Please add some images to the 'input' folder before running the GUI.")
        print("You can also use the 'Browse Image' button in the GUI to load individual images.")
    
    return True

def main():
    """Main function to launch the GUI."""
    print("Image Processor GUI Launcher")
    print("============================")
    
    # Check dependencies
    print("Checking dependencies...")
    if not check_dependencies():
        input("Press Enter to exit...")
        return
    
    # Check folders
    print("Checking folders...")
    check_folders()
    
    # Try to import and run the GUI
    try:
        print("Starting GUI...")
        from simple_gui import main as gui_main
        gui_main()
        
    except ImportError as e:
        print(f"Error importing GUI: {e}")
        print("Make sure all files are in the same directory.")
        input("Press Enter to exit...")
        
    except Exception as e:
        print(f"Error running GUI: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main() 