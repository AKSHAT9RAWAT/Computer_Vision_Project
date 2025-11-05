#!/usr/bin/env python3
"""
Simple Image Processor GUI
A user-friendly interface for the image processor with side-by-side comparison.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import os
from pathlib import Path
import threading
from image_processor import ImageProcessor

class SimpleImageProcessorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Processor GUI - Advanced")
        self.root.geometry("1400x800")
        
        # Set modern theme and fonts
        self.setup_styles()
        
        # Initialize variables
        self.input_folder = "input"
        self.output_folder = "output"
        self.current_image_path = None
        self.processed_image = None
        self.original_image = None
        self.original_preview = None
        self.processed_preview = None
        
        # Initialize processor
        self.processor = ImageProcessor(self.input_folder, self.output_folder)
        
        # Create GUI
        self.create_widgets()
        self.update_dataset_info()

    def setup_styles(self):
        """Setup modern styles and fonts."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure modern fonts
        self.title_font = ('Segoe UI', 18, 'bold')
        self.heading_font = ('Segoe UI', 12, 'bold')
        self.body_font = ('Segoe UI', 10)
        self.small_font = ('Segoe UI', 9)
        
        # Configure styles
        style.configure('Title.TLabel', font=self.title_font, foreground='#2c3e50')
        style.configure('Heading.TLabel', font=self.heading_font, foreground='#34495e')
        style.configure('Body.TLabel', font=self.body_font)
        style.configure('Small.TLabel', font=self.small_font)
        
        # Configure button styles
        style.configure('Action.TButton', font=self.body_font, padding=5)
        style.configure('Primary.TButton', font=self.body_font, padding=5)
        
        # Configure frame styles
        style.configure('Card.TFrame', relief='solid', borderwidth=1)
        
        # Set background color
        self.root.configure(bg='#ecf0f1')

    def create_widgets(self):
        """Create the GUI widgets."""
        
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Title with modern styling
        title_frame = ttk.Frame(main_frame)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(title_frame, text="🎨 Image Processor", 
                               style='Title.TLabel', foreground='#2c3e50')
        title_label.pack()
        
        subtitle_label = ttk.Label(title_frame, text="Advanced Image Processing with Real-time Comparison", 
                                  style='Small.TLabel', foreground='#7f8c8d')
        subtitle_label.pack()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Single Image Tab
        self.create_single_image_tab()
        
        # Batch Processing Tab
        self.create_batch_tab()
        
        # Status bar with modern styling
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=(15, 0))
        
        self.status_var = tk.StringVar()
        self.status_var.set("✨ Ready to process images")
        status_bar = ttk.Label(status_frame, textvariable=self.status_var, 
                              style='Body.TLabel', relief=tk.SUNKEN, 
                              background='#bdc3c7', foreground='#2c3e50')
        status_bar.pack(fill=tk.X)

    def create_single_image_tab(self):
        """Create single image processing tab with side-by-side comparison."""
        single_frame = ttk.Frame(self.notebook)
        self.notebook.add(single_frame, text="🖼️ Single Image Processing")
        
        # Top panel - Image selection
        selection_frame = ttk.LabelFrame(single_frame, text="📁 Image Selection", 
                                       style='Card.TFrame')
        selection_frame.pack(fill=tk.X, padx=10, pady=(10, 5))
        
        button_frame = ttk.Frame(selection_frame)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(button_frame, text="📂 Browse Image", 
                  command=self.browse_image, style='Action.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="📁 Load from Input", 
                  command=self.load_from_input, style='Action.TButton').pack(side=tk.LEFT, padx=(0, 10))
        
        # Middle panel - Image comparison
        comparison_frame = ttk.LabelFrame(single_frame, text="🔄 Image Comparison", 
                                        style='Card.TFrame')
        comparison_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create side-by-side comparison
        comparison_panel = ttk.Frame(comparison_frame)
        comparison_panel.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left side - Original image
        original_frame = ttk.LabelFrame(comparison_panel, text="📷 Original Image", 
                                      style='Card.TFrame')
        original_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.original_canvas = tk.Canvas(original_frame, bg='#f8f9fa', highlightthickness=0)
        self.original_canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Right side - Processed image
        processed_frame = ttk.LabelFrame(comparison_panel, text="✨ Processed Image", 
                                       style='Card.TFrame')
        processed_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        self.processed_canvas = tk.Canvas(processed_frame, bg='#f8f9fa', highlightthickness=0)
        self.processed_canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Bottom panel - Controls
        control_frame = ttk.LabelFrame(single_frame, text="⚙️ Processing Controls", 
                                     style='Card.TFrame')
        control_frame.pack(fill=tk.X, padx=10, pady=(5, 10))
        
        control_panel = ttk.Frame(control_frame)
        control_panel.pack(fill=tk.X, padx=10, pady=10)
        
        # Left side - Operation selection
        operation_frame = ttk.Frame(control_panel)
        operation_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        ttk.Label(operation_frame, text="🔧 Operation:", 
                 style='Heading.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.operation_var = tk.StringVar()
        self.operation_combo = ttk.Combobox(operation_frame, textvariable=self.operation_var, 
                                           values=['gaussian_blur', 'threshold', 'edge_detection', 'color_filter',
                                                   'connected_components', 'hough_lines', 'hough_circles',
                                                   'face_detection', 'optical_flow'],
                                           state="readonly", font=self.body_font)
        self.operation_combo.pack(fill=tk.X, pady=(0, 10))
        self.operation_combo.bind('<<ComboboxSelected>>', self.on_operation_change)
        
        # Parameters frame
        self.params_frame = ttk.LabelFrame(operation_frame, text="📊 Parameters", 
                                         style='Card.TFrame')
        self.params_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Right side - Control buttons
        button_panel = ttk.Frame(control_panel)
        button_panel.pack(side=tk.RIGHT, padx=(20, 0))
        
        ttk.Button(button_panel, text="🚀 Apply Operation", 
                  command=self.apply_operation, style='Primary.TButton').pack(fill=tk.X, pady=2)
        ttk.Button(button_panel, text="🔄 Reset Image", 
                  command=self.reset_image, style='Action.TButton').pack(fill=tk.X, pady=2)
        ttk.Button(button_panel, text="💾 Save Image", 
                  command=self.save_image, style='Action.TButton').pack(fill=tk.X, pady=2)

    def create_batch_tab(self):
        """Create batch processing tab with modern styling."""
        batch_frame = ttk.Frame(self.notebook)
        self.notebook.add(batch_frame, text="📦 Batch Processing")
        
        # Left panel - Dataset info
        left_panel = ttk.Frame(batch_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Dataset info with modern styling
        info_frame = ttk.LabelFrame(left_panel, text="📊 Dataset Information", 
                                  style='Card.TFrame')
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        self.dataset_text = tk.Text(info_frame, height=15, width=50, 
                                   font=self.body_font, bg='#f8f9fa', 
                                   relief=tk.FLAT, borderwidth=0)
        self.dataset_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Right panel - Processing controls
        right_panel = ttk.Frame(batch_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        # Processing options with modern styling
        options_frame = ttk.LabelFrame(right_panel, text="🎯 Processing Options", 
                                     style='Card.TFrame')
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Preset buttons with icons
        ttk.Button(options_frame, text="🧹 Noise Removal", 
                  command=lambda: self.run_preset('noise_removal'), 
                  style='Action.TButton').pack(fill=tk.X, pady=2)
        ttk.Button(options_frame, text="🔍 Edge Detection", 
                  command=lambda: self.run_preset('edge_detection'), 
                  style='Action.TButton').pack(fill=tk.X, pady=2)
        ttk.Button(options_frame, text="📄 Document Processing", 
                  command=lambda: self.run_preset('document'), 
                  style='Action.TButton').pack(fill=tk.X, pady=2)
        ttk.Button(options_frame, text="🎨 Artistic Effects", 
                  command=lambda: self.run_preset('artistic'), 
                  style='Action.TButton').pack(fill=tk.X, pady=2)
        
        # Custom processing
        custom_frame = ttk.LabelFrame(right_panel, text="⚙️ Custom Processing", 
                                    style='Card.TFrame')
        custom_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(custom_frame, text="🔧 Operation:", 
                 style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
        self.batch_operation_var = tk.StringVar()
        self.batch_operation_combo = ttk.Combobox(custom_frame, textvariable=self.batch_operation_var,
                                                 values=['gaussian_blur', 'threshold', 'edge_detection', 'color_filter',
                                                         'connected_components', 'hough_lines', 'hough_circles',
                                                         'face_detection'],
                                                 state="readonly", font=self.body_font)
        self.batch_operation_combo.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        ttk.Button(custom_frame, text="🚀 Run Custom Operation", 
                  command=self.run_custom_operation, 
                  style='Primary.TButton').pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Progress with modern styling
        progress_frame = ttk.LabelFrame(right_panel, text="📈 Progress", 
                                      style='Card.TFrame')
        progress_frame.pack(fill=tk.X)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, length=200)
        self.progress_bar.pack(fill=tk.X, padx=10, pady=10)
        
        self.progress_label = ttk.Label(progress_frame, text="✨ Ready", 
                                      style='Body.TLabel')
        self.progress_label.pack(pady=(0, 10))

    def browse_image(self):
        """Browse for an image file."""
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif")]
        )
        if file_path:
            self.load_image(file_path)

    def load_from_input(self):
        """Load an image from the input folder."""
        image_files = self.processor.get_image_files()
        if not image_files:
            messagebox.showwarning("No Images", "No images found in input folder!")
            return
        
        # Simple selection - just take the first image
        first_image = image_files[0]
        self.load_image(str(first_image))

    def load_image(self, image_path):
        """Load an image for processing."""
        try:
            self.current_image_path = image_path
            self.original_image = cv2.imread(image_path)
            if self.original_image is None:
                messagebox.showerror("Error", "Failed to load image!")
                return
            
            self.processed_image = self.original_image.copy()
            self.update_comparison()
            self.status_var.set(f"📸 Loaded: {Path(image_path).name}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error loading image: {e}")

    def update_comparison(self):
        """Update both original and processed image previews."""
        if self.original_image is None:
            return
        
        # Update original image
        self.update_single_preview(self.original_image, self.original_canvas, "Original")
        
        # Update processed image
        if self.processed_image is not None:
            self.update_single_preview(self.processed_image, self.processed_canvas, "Processed")

    def update_single_preview(self, image, canvas, image_type):
        """Update a single image preview."""
        if image is None:
            return
        
        # Resize image for preview
        height, width = image.shape[:2]
        max_size = 350  # Smaller size for side-by-side comparison
        
        if width > max_size or height > max_size:
            scale = min(max_size / width, max_size / height)
            new_width = int(width * scale)
            new_height = int(height * scale)
            preview_img = cv2.resize(image, (new_width, new_height))
        else:
            preview_img = image.copy()
        
        # Convert BGR to RGB for PIL
        preview_img_rgb = cv2.cvtColor(preview_img, cv2.COLOR_BGR2RGB)
        
        # Convert to PIL Image
        pil_image = Image.fromarray(preview_img_rgb)
        photo_image = ImageTk.PhotoImage(pil_image)
        
        # Store reference to prevent garbage collection
        if image_type == "Original":
            self.original_preview = photo_image
        else:
            self.processed_preview = photo_image
        
        # Update canvas
        canvas.delete("all")
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()
        
        if canvas_width > 1 and canvas_height > 1:
            x = (canvas_width - photo_image.width()) // 2
            y = (canvas_height - photo_image.height()) // 2
            canvas.create_image(x, y, anchor=tk.NW, image=photo_image)
            
            # Add image info text
            info_text = f"{image_type}: {width}x{height}"
            canvas.create_text(10, 10, text=info_text, anchor=tk.NW, 
                             fill='#2c3e50', font=self.small_font)

    def on_operation_change(self, event=None):
        """Handle operation selection change."""
        # Clear previous parameters
        for widget in self.params_frame.winfo_children():
            widget.destroy()
        
        operation = self.operation_var.get()
        if operation == 'gaussian_blur':
            ttk.Label(self.params_frame, text="🔧 Kernel Size (e.g., 15,15):", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
            self.kernel_size_var = tk.StringVar(value="15,15")
            ttk.Entry(self.params_frame, textvariable=self.kernel_size_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 10))
            
        elif operation == 'threshold':
            ttk.Label(self.params_frame, text="🔧 Threshold Value:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
            self.threshold_value_var = tk.StringVar(value="127")
            ttk.Entry(self.params_frame, textvariable=self.threshold_value_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 10))
            
        elif operation == 'edge_detection':
            ttk.Label(self.params_frame, text="🔧 Low Threshold:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
            self.low_threshold_var = tk.StringVar(value="50")
            ttk.Entry(self.params_frame, textvariable=self.low_threshold_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            
            ttk.Label(self.params_frame, text="🔧 High Threshold:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.high_threshold_var = tk.StringVar(value="150")
            ttk.Entry(self.params_frame, textvariable=self.high_threshold_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 10))

        elif operation == 'connected_components':
            ttk.Label(self.params_frame, text="🔧 Threshold Value:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
            self.cc_thresh_var = tk.StringVar(value="127")
            ttk.Entry(self.params_frame, textvariable=self.cc_thresh_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            ttk.Label(self.params_frame, text="🔧 Minimum Area:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.cc_min_area_var = tk.StringVar(value="100")
            ttk.Entry(self.params_frame, textvariable=self.cc_min_area_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 10))

        elif operation == 'hough_lines':
            ttk.Label(self.params_frame, text="🔧 Threshold:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
            self.hl_threshold_var = tk.StringVar(value="150")
            ttk.Entry(self.params_frame, textvariable=self.hl_threshold_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            ttk.Label(self.params_frame, text="🔧 Min Line Length:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.hl_min_len_var = tk.StringVar(value="50")
            ttk.Entry(self.params_frame, textvariable=self.hl_min_len_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            ttk.Label(self.params_frame, text="🔧 Max Line Gap:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.hl_max_gap_var = tk.StringVar(value="10")
            ttk.Entry(self.params_frame, textvariable=self.hl_max_gap_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 10))

        elif operation == 'hough_circles':
            ttk.Label(self.params_frame, text="🔧 dp (accumulator inverse ratio):", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
            self.hc_dp_var = tk.StringVar(value="1.2")
            ttk.Entry(self.params_frame, textvariable=self.hc_dp_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            ttk.Label(self.params_frame, text="🔧 minDist:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.hc_minDist_var = tk.StringVar(value="30")
            ttk.Entry(self.params_frame, textvariable=self.hc_minDist_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            ttk.Label(self.params_frame, text="🔧 param1 / param2:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.hc_param1_var = tk.StringVar(value="100")
            self.hc_param2_var = tk.StringVar(value="30")
            pair_frame = ttk.Frame(self.params_frame)
            pair_frame.pack(fill=tk.X, padx=10, pady=(0,5))
            ttk.Entry(pair_frame, textvariable=self.hc_param1_var, width=10, font=self.body_font).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0,5))
            ttk.Entry(pair_frame, textvariable=self.hc_param2_var, width=10, font=self.body_font).pack(side=tk.LEFT, expand=True, fill=tk.X)
            ttk.Label(self.params_frame, text="🔧 minRadius / maxRadius:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.hc_minR_var = tk.StringVar(value="0")
            self.hc_maxR_var = tk.StringVar(value="0")
            pair2 = ttk.Frame(self.params_frame)
            pair2.pack(fill=tk.X, padx=10, pady=(0,10))
            ttk.Entry(pair2, textvariable=self.hc_minR_var, width=10, font=self.body_font).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0,5))
            ttk.Entry(pair2, textvariable=self.hc_maxR_var, width=10, font=self.body_font).pack(side=tk.LEFT, expand=True, fill=tk.X)

        elif operation == 'face_detection':
            ttk.Label(self.params_frame, text="🔧 scaleFactor:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 0))
            self.fd_scale_var = tk.StringVar(value="1.1")
            ttk.Entry(self.params_frame, textvariable=self.fd_scale_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            ttk.Label(self.params_frame, text="🔧 minNeighbors:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 0))
            self.fd_neighbors_var = tk.StringVar(value="5")
            ttk.Entry(self.params_frame, textvariable=self.fd_neighbors_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 5))
            ttk.Label(self.params_frame, text="🔧 minSize (e.g., 30,30):", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(5, 10))
            self.fd_minsize_var = tk.StringVar(value="30,30")
            ttk.Entry(self.params_frame, textvariable=self.fd_minsize_var, 
                     font=self.body_font).pack(fill=tk.X, padx=10, pady=(0, 10))

        elif operation == 'optical_flow':
            ttk.Label(self.params_frame, text="📷 Select next image for optical flow:", 
                     style='Body.TLabel').pack(anchor=tk.W, padx=10, pady=(10, 5))
            self.of_next_label = ttk.Label(self.params_frame, text="No file selected", style='Small.TLabel')
            self.of_next_label.pack(anchor=tk.W, padx=10, pady=(0,5))
            def pick_next():
                path = filedialog.askopenfilename(title="Select next image",
                                                  filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif")])
                if path:
                    self.optical_flow_next_path = path
                    self.of_next_label.config(text=Path(path).name)
            self.optical_flow_next_path = None
            ttk.Button(self.params_frame, text="📂 Choose Next Image", command=pick_next, style='Action.TButton').pack(anchor=tk.W, padx=10, pady=(0,10))

    def apply_operation(self):
        """Apply the selected operation to the current image."""
        if self.processed_image is None:
            messagebox.showwarning("No Image", "Please load an image first!")
            return
        
        operation = self.operation_var.get()
        if not operation:
            messagebox.showwarning("No Operation", "Please select an operation!")
            return
        
        try:
            if operation == 'gaussian_blur':
                kernel_size = tuple(map(int, self.kernel_size_var.get().split(',')))
                self.processed_image = self.processor.apply_gaussian_blur(self.processed_image, kernel_size, 0)
                
            elif operation == 'threshold':
                threshold_value = int(self.threshold_value_var.get())
                self.processed_image = self.processor.apply_threshold(self.processed_image, threshold_value)
                
            elif operation == 'edge_detection':
                low_threshold = int(self.low_threshold_var.get())
                high_threshold = int(self.high_threshold_var.get())
                self.processed_image = self.processor.apply_edge_detection(self.processed_image, 'canny', 
                                                                        low_threshold=low_threshold, high_threshold=high_threshold)
                
            elif operation == 'color_filter':
                self.processed_image = self.processor.apply_color_filter(self.processed_image, 'grayscale')

            elif operation == 'connected_components':
                thresh = int(self.cc_thresh_var.get())
                min_area = int(self.cc_min_area_var.get())
                annotated, stats = self.processor.label_and_count_objects(self.processed_image, threshold_value=thresh, min_area=min_area)
                self.processed_image = annotated
                self.status_var.set(f"🧮 Objects detected: {stats['num_objects']}")

            elif operation == 'hough_lines':
                thr = int(self.hl_threshold_var.get())
                min_len = int(self.hl_min_len_var.get())
                max_gap = int(self.hl_max_gap_var.get())
                self.processed_image = self.processor.detect_hough_lines(self.processed_image, threshold=thr, 
                                                                         min_line_length=min_len, max_line_gap=max_gap)

            elif operation == 'hough_circles':
                dp = float(self.hc_dp_var.get())
                minDist = float(self.hc_minDist_var.get())
                p1 = float(self.hc_param1_var.get())
                p2 = float(self.hc_param2_var.get())
                minR = int(self.hc_minR_var.get())
                maxR = int(self.hc_maxR_var.get())
                self.processed_image = self.processor.detect_hough_circles(self.processed_image, dp=dp, minDist=minDist,
                                                                           param1=p1, param2=p2, minRadius=minR, maxRadius=maxR)

            elif operation == 'face_detection':
                scale = float(self.fd_scale_var.get())
                neighbors = int(self.fd_neighbors_var.get())
                min_w, min_h = map(int, self.fd_minsize_var.get().split(','))
                self.processed_image = self.processor.detect_faces(self.processed_image, scaleFactor=scale,
                                                                   minNeighbors=neighbors, minSize=(min_w, min_h))

            elif operation == 'optical_flow':
                if not getattr(self, 'optical_flow_next_path', None):
                    messagebox.showwarning("Optical Flow", "Please choose a next image for optical flow.")
                    return
                next_img = cv2.imread(self.optical_flow_next_path)
                if next_img is None:
                    messagebox.showerror("Error", "Failed to load the next image for optical flow.")
                    return
                self.processed_image = self.processor.compute_optical_flow(self.processed_image, next_img)
            
            self.update_comparison()
            self.status_var.set(f"✨ Applied {operation}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error applying operation: {e}")

    def reset_image(self):
        """Reset the processed image to original."""
        if self.original_image is not None:
            self.processed_image = self.original_image.copy()
            self.update_comparison()
            self.status_var.set("🔄 Image reset to original")

    def save_image(self):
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
                messagebox.showinfo("Success", "💾 Image saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Error saving image: {e}")

    def update_dataset_info(self):
        """Update dataset information."""
        image_files = self.processor.get_image_files()
        
        info_text = f"📊 Dataset Information:\n\n"
        info_text += f"📁 Total images found: {len(image_files)}\n\n"
        info_text += "📸 Image files:\n"
        for img_file in image_files[:20]:  # Show first 20
            info_text += f"  • {img_file.name}\n"
        if len(image_files) > 20:
            info_text += f"  ... and {len(image_files) - 20} more\n"
        
        self.dataset_text.delete(1.0, tk.END)
        self.dataset_text.insert(1.0, info_text)

    def run_preset(self, preset_name):
        """Run a processing preset."""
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
                {'name': 'adaptive_threshold', 'params': {'adaptive_method': 'gaussian', 'threshold_type': 'binary', 'block_size': 11, 'c': 2}}
            ],
            'artistic': [
                {'name': 'color_filter', 'params': {'filter_type': 'sepia'}},
                {'name': 'gaussian_blur', 'params': {'kernel_size': (3, 3), 'sigma': 0}}
            ]
        }
        
        if preset_name in presets:
            self.run_batch_processing(presets[preset_name])

    def run_custom_operation(self):
        """Run a custom operation on all images."""
        operation = self.batch_operation_var.get()
        if not operation:
            messagebox.showwarning("No Operation", "Please select an operation!")
            return
        
        # Create operation with default parameters
        operations = [{'name': operation, 'params': self.get_default_params(operation)}]
        self.run_batch_processing(operations)

    def run_batch_processing(self, operations):
        """Run batch processing in a separate thread."""
        def process():
            try:
                self.progress_var.set(0)
                self.progress_label.config(text="🔄 Processing...")
                self.status_var.set("🚀 Batch processing started...")
                
                results = self.processor.process_all_images(operations)
                
                self.progress_var.set(100)
                self.progress_label.config(text=f"✅ {results['processed']}/{results['total_images']} images processed")
                
                messagebox.showinfo("Complete", f"🎉 Successfully processed {results['processed']} out of {results['total_images']} images!")
                self.status_var.set("✨ Batch processing completed")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error during batch processing: {e}")
                self.status_var.set("❌ Batch processing failed")
        
        # Run in separate thread
        thread = threading.Thread(target=process)
        thread.daemon = True
        thread.start()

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
        elif operation == 'connected_components':
            return {'threshold_value': 127, 'min_area': 100}
        elif operation == 'hough_lines':
            return {'threshold': 150, 'min_line_length': 50, 'max_line_gap': 10}
        elif operation == 'hough_circles':
            return {'dp': 1.2, 'minDist': 30, 'param1': 100, 'param2': 30, 'minRadius': 0, 'maxRadius': 0}
        elif operation == 'face_detection':
            return {'scaleFactor': 1.1, 'minNeighbors': 5, 'minSize': (30, 30)}
        else:
            return {}

def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = SimpleImageProcessorGUI(root)
    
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