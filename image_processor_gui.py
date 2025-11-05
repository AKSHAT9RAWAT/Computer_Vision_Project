#!/usr/bin/env python3
"""
Image Processor GUI Application
A user-friendly interface for the image processor with single image and batch processing capabilities.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import cv2
import numpy as np
import os
from pathlib import Path
import threading
import queue
from image_processor import ImageProcessor
import json

class ImageProcessorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Processor - Advanced GUI")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize variables
        self.input_folder = "input"
        self.output_folder = "output"
        self.current_image_path = None
        self.processed_image = None
        self.original_image = None
        self.preview_image = None
        self.processing_queue = queue.Queue()
        
        # Initialize processor
        self.processor = ImageProcessor(self.input_folder, self.output_folder)
        
        # Create GUI components
        self.create_widgets()
        self.setup_styles()
        
        # Start processing thread
        self.processing_thread = threading.Thread(target=self.processing_worker, daemon=True)
        self.processing_thread.start()
        
        # Load available operations
        self.load_available_operations()
        
        # Update image list
        self.update_image_list()

    def create_widgets(self):
        """Create all GUI widgets."""
        
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(main_frame, text="Image Processor", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=(0, 20))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Single Image Processing Tab
        self.create_single_image_tab()
        
        # Batch Processing Tab
        self.create_batch_processing_tab()
        
        # Settings Tab
        self.create_settings_tab()
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(fill=tk.X, pady=(10, 0))

    def create_single_image_tab(self):
        """Create the single image processing tab."""
        single_frame = ttk.Frame(self.notebook)
        self.notebook.add(single_frame, text="Single Image Processing")
        
        # Left panel - Image selection and preview
        left_panel = ttk.Frame(single_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Image selection
        selection_frame = ttk.LabelFrame(left_panel, text="Image Selection")
        selection_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(selection_frame, text="Browse Image", 
                  command=self.browse_single_image).pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Button(selection_frame, text="Load from Input Folder", 
                  command=self.load_from_input).pack(side=tk.LEFT, padx=5, pady=5)
        
        # Image preview
        preview_frame = ttk.LabelFrame(left_panel, text="Image Preview")
        preview_frame.pack(fill=tk.BOTH, expand=True)
        
        self.preview_canvas = tk.Canvas(preview_frame, bg='white')
        self.preview_canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Right panel - Operations and controls
        right_panel = ttk.Frame(single_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        # Operations frame
        operations_frame = ttk.LabelFrame(right_panel, text="Processing Operations")
        operations_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Operation selection
        ttk.Label(operations_frame, text="Operation:").pack(anchor=tk.W, padx=5, pady=(5, 0))
        self.operation_var = tk.StringVar()
        self.operation_combo = ttk.Combobox(operations_frame, textvariable=self.operation_var, 
                                           state="readonly", width=20)
        self.operation_combo.pack(fill=tk.X, padx=5, pady=(0, 5))
        self.operation_combo.bind('<<ComboboxSelected>>', self.on_operation_change)
        
        # Parameters frame
        self.params_frame = ttk.LabelFrame(right_panel, text="Parameters")
        self.params_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Preview checkbox
        self.preview_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(right_panel, text="Live Preview", 
                       variable=self.preview_var).pack(anchor=tk.W, pady=(0, 10))
        
        # Control buttons
        control_frame = ttk.Frame(right_panel)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(control_frame, text="Apply Operation", 
                  command=self.apply_single_operation).pack(fill=tk.X, pady=2)
        ttk.Button(control_frame, text="Reset Image", 
                  command=self.reset_single_image).pack(fill=tk.X, pady=2)
        ttk.Button(control_frame, text="Save Processed Image", 
                  command=self.save_processed_image).pack(fill=tk.X, pady=2)

    def create_batch_processing_tab(self):
        """Create the batch processing tab."""
        batch_frame = ttk.Frame(self.notebook)
        self.notebook.add(batch_frame, text="Batch Processing")
        
        # Left panel - Dataset info and operations
        left_panel = ttk.Frame(batch_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Dataset info
        dataset_frame = ttk.LabelFrame(left_panel, text="Dataset Information")
        dataset_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.dataset_info_text = scrolledtext.ScrolledText(dataset_frame, height=8, width=50)
        self.dataset_info_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Operations list
        operations_frame = ttk.LabelFrame(left_panel, text="Processing Pipeline")
        operations_frame.pack(fill=tk.BOTH, expand=True)
        
        # Operations listbox
        self.operations_listbox = tk.Listbox(operations_frame)
        self.operations_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0), pady=5)
        
        # Operations scrollbar
        operations_scrollbar = ttk.Scrollbar(operations_frame, orient=tk.VERTICAL, 
                                           command=self.operations_listbox.yview)
        operations_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=5)
        self.operations_listbox.config(yscrollcommand=operations_scrollbar.set)
        
        # Right panel - Controls and progress
        right_panel = ttk.Frame(batch_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        # Pipeline controls
        pipeline_frame = ttk.LabelFrame(right_panel, text="Pipeline Controls")
        pipeline_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(pipeline_frame, text="Add Operation", 
                  command=self.add_operation_to_pipeline).pack(fill=tk.X, pady=2)
        ttk.Button(pipeline_frame, text="Remove Operation", 
                  command=self.remove_operation_from_pipeline).pack(fill=tk.X, pady=2)
        ttk.Button(pipeline_frame, text="Clear Pipeline", 
                  command=self.clear_pipeline).pack(fill=tk.X, pady=2)
        
        # Processing controls
        processing_frame = ttk.LabelFrame(right_panel, text="Processing Controls")
        processing_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(processing_frame, text="Start Batch Processing", 
                  command=self.start_batch_processing).pack(fill=tk.X, pady=2)
        ttk.Button(processing_frame, text="Stop Processing", 
                  command=self.stop_batch_processing).pack(fill=tk.X, pady=2)
        
        # Progress frame
        progress_frame = ttk.LabelFrame(right_panel, text="Progress")
        progress_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100)
        self.progress_bar.pack(fill=tk.X, padx=5, pady=5)
        
        self.progress_label = ttk.Label(progress_frame, text="0/0 images processed")
        self.progress_label.pack(pady=(0, 5))
        
        # Output size frame
        size_frame = ttk.LabelFrame(right_panel, text="Output Settings")
        size_frame.pack(fill=tk.X)
        
        ttk.Label(size_frame, text="Output Size (WxH):").pack(anchor=tk.W, padx=5, pady=(5, 0))
        size_input_frame = ttk.Frame(size_frame)
        size_input_frame.pack(fill=tk.X, padx=5, pady=(0, 5))
        
        self.width_var = tk.StringVar(value="800")
        self.height_var = tk.StringVar(value="600")
        
        ttk.Entry(size_input_frame, textvariable=self.width_var, width=8).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Label(size_input_frame, text="x").pack(side=tk.LEFT, padx=5)
        ttk.Entry(size_input_frame, textvariable=self.height_var, width=8).pack(side=tk.LEFT, padx=(5, 0))

    def create_settings_tab(self):
        """Create the settings tab."""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="Settings")
        
        # Folders frame
        folders_frame = ttk.LabelFrame(settings_frame, text="Folder Settings")
        folders_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Input folder
        input_frame = ttk.Frame(folders_frame)
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Label(input_frame, text="Input Folder:").pack(side=tk.LEFT)
        self.input_folder_var = tk.StringVar(value=self.input_folder)
        ttk.Entry(input_frame, textvariable=self.input_folder_var, width=30).pack(side=tk.LEFT, padx=5)
        ttk.Button(input_frame, text="Browse", 
                  command=self.browse_input_folder).pack(side=tk.LEFT)
        
        # Output folder
        output_frame = ttk.Frame(folders_frame)
        output_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Label(output_frame, text="Output Folder:").pack(side=tk.LEFT)
        self.output_folder_var = tk.StringVar(value=self.output_folder)
        ttk.Entry(output_frame, textvariable=self.output_folder_var, width=30).pack(side=tk.LEFT, padx=5)
        ttk.Button(output_frame, text="Browse", 
                  command=self.browse_output_folder).pack(side=tk.LEFT)
        
        # Apply settings button
        ttk.Button(folders_frame, text="Apply Settings", 
                  command=self.apply_settings).pack(pady=10)
        
        # Presets frame
        presets_frame = ttk.LabelFrame(settings_frame, text="Processing Presets")
        presets_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Preset buttons
        presets_buttons_frame = ttk.Frame(presets_frame)
        presets_buttons_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(presets_buttons_frame, text="Noise Removal", 
                  command=lambda: self.load_preset('noise_removal')).pack(side=tk.LEFT, padx=2)
        ttk.Button(presets_buttons_frame, text="Edge Detection", 
                  command=lambda: self.load_preset('edge_detection')).pack(side=tk.LEFT, padx=2)
        ttk.Button(presets_buttons_frame, text="Document Processing", 
                  command=lambda: self.load_preset('document')).pack(side=tk.LEFT, padx=2)
        ttk.Button(presets_buttons_frame, text="Artistic Effects", 
                  command=lambda: self.load_preset('artistic')).pack(side=tk.LEFT, padx=2)

    def setup_styles(self):
        """Setup custom styles for the GUI."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Status.TLabel', font=('Arial', 9))

    def load_available_operations(self):
        """Load available operations into the combobox."""
        operations = [
            'gaussian_blur',
            'median_blur', 
            'bilateral_filter',
            'threshold',
            'adaptive_threshold',
            'morphological',
            'noise_removal',
            'edge_detection',
            'histogram_equalization',
            'color_filter'
        ]
        self.operation_combo['values'] = operations
        if operations:
            self.operation_combo.set(operations[0])

    def browse_single_image(self):
        """Browse for a single image file."""
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif")]
        )
        if file_path:
            self.load_single_image(file_path)

    def load_from_input(self):
        """Load an image from the input folder."""
        image_files = self.processor.get_image_files()
        if not image_files:
            messagebox.showwarning("No Images", "No images found in input folder!")
            return
        
        # Create a simple dialog to select image
        dialog = tk.Toplevel(self.root)
        dialog.title("Select Image from Input Folder")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Select an image:").pack(pady=10)
        
        listbox = tk.Listbox(dialog)
        listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for img_file in image_files:
            listbox.insert(tk.END, img_file.name)
        
        def on_select():
            selection = listbox.curselection()
            if selection:
                selected_file = image_files[selection[0]]
                self.load_single_image(str(selected_file))
                dialog.destroy()
        
        ttk.Button(dialog, text="Select", command=on_select).pack(pady=10)

    def load_single_image(self, image_path):
        """Load a single image for processing."""
        try:
            self.current_image_path = image_path
            self.original_image = cv2.imread(image_path)
            if self.original_image is None:
                messagebox.showerror("Error", "Failed to load image!")
                return
            
            self.processed_image = self.original_image.copy()
            self.update_preview()
            self.status_var.set(f"Loaded: {Path(image_path).name}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error loading image: {e}")

    def update_preview(self):
        """Update the image preview."""
        if self.processed_image is None:
            return
        
        # Resize image for preview
        height, width = self.processed_image.shape[:2]
        max_size = 400
        
        if width > max_size or height > max_size:
            scale = min(max_size / width, max_size / height)
            new_width = int(width * scale)
            new_height = int(height * scale)
            preview_img = cv2.resize(self.processed_image, (new_width, new_height))
        else:
            preview_img = self.processed_image.copy()
        
        # Convert BGR to RGB for PIL
        preview_img_rgb = cv2.cvtColor(preview_img, cv2.COLOR_BGR2RGB)
        
        # Convert to PIL Image
        pil_image = Image.fromarray(preview_img_rgb)
        self.preview_image = ImageTk.PhotoImage(pil_image)
        
        # Update canvas
        self.preview_canvas.delete("all")
        canvas_width = self.preview_canvas.winfo_width()
        canvas_height = self.preview_canvas.winfo_height()
        
        if canvas_width > 1 and canvas_height > 1:
            x = (canvas_width - self.preview_image.width()) // 2
            y = (canvas_height - self.preview_image.height()) // 2
            self.preview_canvas.create_image(x, y, anchor=tk.NW, image=self.preview_image)

    def on_operation_change(self, event=None):
        """Handle operation selection change."""
        # Clear previous parameters
        for widget in self.params_frame.winfo_children():
            widget.destroy()
        
        operation = self.operation_var.get()
        if not operation:
            return
        
        # Create parameter widgets based on operation
        self.create_parameter_widgets(operation)

    def create_parameter_widgets(self, operation):
        """Create parameter widgets for the selected operation."""
        if operation == 'gaussian_blur':
            ttk.Label(self.params_frame, text="Kernel Size:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.kernel_size_var = tk.StringVar(value="15,15")
            ttk.Entry(self.params_frame, textvariable=self.kernel_size_var).pack(fill=tk.X, padx=5, pady=(0, 5))
            
            ttk.Label(self.params_frame, text="Sigma:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.sigma_var = tk.StringVar(value="0")
            ttk.Entry(self.params_frame, textvariable=self.sigma_var).pack(fill=tk.X, padx=5, pady=(0, 5))
            
        elif operation == 'threshold':
            ttk.Label(self.params_frame, text="Threshold Value:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.threshold_value_var = tk.StringVar(value="127")
            ttk.Entry(self.params_frame, textvariable=self.threshold_value_var).pack(fill=tk.X, padx=5, pady=(0, 5))
            
            ttk.Label(self.params_frame, text="Threshold Type:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.threshold_type_var = tk.StringVar(value="binary")
            threshold_types = ['binary', 'binary_inv', 'trunc', 'tozero', 'tozero_inv']
            ttk.Combobox(self.params_frame, textvariable=self.threshold_type_var, 
                        values=threshold_types, state="readonly").pack(fill=tk.X, padx=5, pady=(0, 5))
            
        elif operation == 'edge_detection':
            ttk.Label(self.params_frame, text="Method:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.edge_method_var = tk.StringVar(value="canny")
            edge_methods = ['canny', 'sobel', 'laplacian']
            ttk.Combobox(self.params_frame, textvariable=self.edge_method_var, 
                        values=edge_methods, state="readonly").pack(fill=tk.X, padx=5, pady=(0, 5))
            
            ttk.Label(self.params_frame, text="Low Threshold:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.low_threshold_var = tk.StringVar(value="50")
            ttk.Entry(self.params_frame, textvariable=self.low_threshold_var).pack(fill=tk.X, padx=5, pady=(0, 5))
            
            ttk.Label(self.params_frame, text="High Threshold:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.high_threshold_var = tk.StringVar(value="150")
            ttk.Entry(self.params_frame, textvariable=self.high_threshold_var).pack(fill=tk.X, padx=5, pady=(0, 5))
            
        elif operation == 'color_filter':
            ttk.Label(self.params_frame, text="Filter Type:").pack(anchor=tk.W, padx=5, pady=(5, 0))
            self.filter_type_var = tk.StringVar(value="grayscale")
            filter_types = ['grayscale', 'sepia', 'invert']
            ttk.Combobox(self.params_frame, textvariable=self.filter_type_var, 
                        values=filter_types, state="readonly").pack(fill=tk.X, padx=5, pady=(0, 5))

    def apply_single_operation(self):
        """Apply the selected operation to the current image."""
        if self.processed_image is None:
            messagebox.showwarning("No Image", "Please load an image first!")
            return
        
        operation = self.operation_var.get()
        if not operation:
            messagebox.showwarning("No Operation", "Please select an operation!")
            return
        
        try:
            # Get parameters
            params = self.get_operation_parameters(operation)
            
            # Apply operation
            if operation == 'gaussian_blur':
                kernel_size = tuple(map(int, self.kernel_size_var.get().split(',')))
                sigma = float(self.sigma_var.get())
                self.processed_image = self.processor.apply_gaussian_blur(self.processed_image, kernel_size, sigma)
                
            elif operation == 'threshold':
                threshold_value = int(self.threshold_value_var.get())
                threshold_type = self.threshold_type_var.get()
                self.processed_image = self.processor.apply_threshold(self.processed_image, threshold_value, 255, threshold_type)
                
            elif operation == 'edge_detection':
                method = self.edge_method_var.get()
                low_threshold = int(self.low_threshold_var.get())
                high_threshold = int(self.high_threshold_var.get())
                self.processed_image = self.processor.apply_edge_detection(self.processed_image, method, 
                                                                        low_threshold=low_threshold, high_threshold=high_threshold)
                
            elif operation == 'color_filter':
                filter_type = self.filter_type_var.get()
                self.processed_image = self.processor.apply_color_filter(self.processed_image, filter_type)
                
            # Update preview
            self.update_preview()
            self.status_var.set(f"Applied {operation}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error applying operation: {e}")

    def get_operation_parameters(self, operation):
        """Get parameters for the selected operation."""
        params = {}
        
        if operation == 'gaussian_blur':
            params['kernel_size'] = tuple(map(int, self.kernel_size_var.get().split(',')))
            params['sigma'] = float(self.sigma_var.get())
        elif operation == 'threshold':
            params['threshold_value'] = int(self.threshold_value_var.get())
            params['threshold_type'] = self.threshold_type_var.get()
        elif operation == 'edge_detection':
            params['method'] = self.edge_method_var.get()
            params['low_threshold'] = int(self.low_threshold_var.get())
            params['high_threshold'] = int(self.high_threshold_var.get())
        elif operation == 'color_filter':
            params['filter_type'] = self.filter_type_var.get()
            
        return params

    def reset_single_image(self):
        """Reset the processed image to original."""
        if self.original_image is not None:
            self.processed_image = self.original_image.copy()
            self.update_preview()
            self.status_var.set("Image reset to original")

    def save_processed_image(self):
        """Save the processed image."""
        if self.processed_image is None:
            messagebox.showwarning("No Image", "No processed image to save!")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save Processed Image",
            defaultextension=".jpg",
            filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                cv2.imwrite(file_path, self.processed_image)
                messagebox.showinfo("Success", "Image saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Error saving image: {e}")

    def update_image_list(self):
        """Update the image list in batch processing."""
        image_files = self.processor.get_image_files()
        
        # Update dataset info
        info_text = f"Total images found: {len(image_files)}\n\n"
        info_text += "Image files:\n"
        for img_file in image_files[:10]:  # Show first 10
            info_text += f"  • {img_file.name}\n"
        if len(image_files) > 10:
            info_text += f"  ... and {len(image_files) - 10} more\n"
        
        self.dataset_info_text.delete(1.0, tk.END)
        self.dataset_info_text.insert(1.0, info_text)

    def add_operation_to_pipeline(self):
        """Add an operation to the processing pipeline."""
        # Create a simple dialog to add operation
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Operation")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Select operation:").pack(pady=10)
        
        operation_var = tk.StringVar()
        operation_combo = ttk.Combobox(dialog, textvariable=operation_var, 
                                     values=self.operation_combo['values'], state="readonly")
        operation_combo.pack(pady=10)
        
        def on_add():
            operation = operation_var.get()
            if operation:
                self.operations_listbox.insert(tk.END, operation)
                dialog.destroy()
        
        ttk.Button(dialog, text="Add", command=on_add).pack(pady=10)

    def remove_operation_from_pipeline(self):
        """Remove selected operation from pipeline."""
        selection = self.operations_listbox.curselection()
        if selection:
            self.operations_listbox.delete(selection)

    def clear_pipeline(self):
        """Clear the processing pipeline."""
        self.operations_listbox.delete(0, tk.END)

    def start_batch_processing(self):
        """Start batch processing."""
        # Get operations from listbox
        operations = []
        for i in range(self.operations_listbox.size()):
            operation_name = self.operations_listbox.get(i)
            operations.append({
                'name': operation_name,
                'params': self.get_default_params(operation_name)
            })
        
        if not operations:
            messagebox.showwarning("No Operations", "Please add operations to the pipeline!")
            return
        
        # Get output size
        try:
            width = int(self.width_var.get())
            height = int(self.height_var.get())
            output_size = (width, height)
        except ValueError:
            messagebox.showerror("Invalid Size", "Please enter valid width and height!")
            return
        
        # Start processing in background
        self.processing_queue.put(('batch', operations, output_size))
        self.status_var.set("Batch processing started...")

    def stop_batch_processing(self):
        """Stop batch processing."""
        self.processing_queue.put(('stop', None, None))
        self.status_var.set("Processing stopped")

    def processing_worker(self):
        """Background worker for processing."""
        while True:
            try:
                command, operations, output_size = self.processing_queue.get(timeout=1)
                
                if command == 'batch':
                    self.run_batch_processing(operations, output_size)
                elif command == 'stop':
                    break
                    
            except queue.Empty:
                continue

    def run_batch_processing(self, operations, output_size):
        """Run batch processing."""
        try:
            # Update progress
            self.progress_var.set(0)
            self.progress_label.config(text="Starting...")
            
            # Process images
            results = self.processor.process_all_images(operations, output_size)
            
            # Update progress
            self.progress_var.set(100)
            self.progress_label.config(text=f"{results['processed']}/{results['total_images']} images processed")
            
            # Show results
            messagebox.showinfo("Processing Complete", 
                              f"Successfully processed {results['processed']} out of {results['total_images']} images!")
            
            self.status_var.set("Batch processing completed")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error during batch processing: {e}")
            self.status_var.set("Batch processing failed")

    def get_default_params(self, operation):
        """Get default parameters for an operation."""
        if operation == 'gaussian_blur':
            return {'kernel_size': (15, 15), 'sigma': 0}
        elif operation == 'threshold':
            return {'threshold_value': 127, 'threshold_type': 'binary'}
        elif operation == 'edge_detection':
            return {'method': 'canny', 'low_threshold': 50, 'high_threshold': 150}
        elif operation == 'color_filter':
            return {'filter_type': 'grayscale'}
        else:
            return {}

    def browse_input_folder(self):
        """Browse for input folder."""
        folder = filedialog.askdirectory(title="Select Input Folder")
        if folder:
            self.input_folder_var.set(folder)

    def browse_output_folder(self):
        """Browse for output folder."""
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_folder_var.set(folder)

    def apply_settings(self):
        """Apply folder settings."""
        self.input_folder = self.input_folder_var.get()
        self.output_folder = self.output_folder_var.get()
        self.processor = ImageProcessor(self.input_folder, self.output_folder)
        self.update_image_list()
        messagebox.showinfo("Settings Applied", "Folder settings updated!")

    def load_preset(self, preset_name):
        """Load a processing preset."""
        presets = {
            'noise_removal': [
                {'name': 'noise_removal', 'params': {'method': 'bilateral', 'd': 9, 'sigma_color': 75, 'sigma_space': 75}},
                {'name': 'histogram_equalization', 'params': {}}
            ],
            'edge_detection': [
                {'name': 'gaussian_blur', 'params': {'kernel_size': (5, 5), 'sigma': 0}},
                {'name': 'edge_detection', 'params': {'method': 'canny', 'low_threshold': 50, 'high_threshold': 150}}
            ],
            'document': [
                {'name': 'color_filter', 'params': {'filter_type': 'grayscale'}},
                {'name': 'adaptive_threshold', 'params': {'adaptive_method': 'gaussian', 'threshold_type': 'binary', 'block_size': 11, 'c': 2}},
                {'name': 'morphological', 'params': {'operation': 'closing', 'kernel_size': (3, 3), 'iterations': 1}}
            ],
            'artistic': [
                {'name': 'color_filter', 'params': {'filter_type': 'sepia'}},
                {'name': 'gaussian_blur', 'params': {'kernel_size': (3, 3), 'sigma': 0}}
            ]
        }
        
        if preset_name in presets:
            # Clear current pipeline
            self.clear_pipeline()
            
            # Add preset operations
            for operation in presets[preset_name]:
                self.operations_listbox.insert(tk.END, operation['name'])
            
            messagebox.showinfo("Preset Loaded", f"Loaded {preset_name} preset!")

def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = ImageProcessorGUI(root)
    
    # Center the window
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main() 