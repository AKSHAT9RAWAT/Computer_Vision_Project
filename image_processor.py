import cv2
import numpy as np
import os
from pathlib import Path
from typing import Tuple, Optional, List
import logging

class ImageProcessor:
    """
    A comprehensive image processor that implements various image processing techniques.
    Supports blurring, thresholding, filtering, noise removal, and more.
    """
    
    def __init__(self, input_folder: str = "input", output_folder: str = "output"):
        """
        Initialize the image processor.
        
        Args:
            input_folder (str): Path to input folder containing images
            output_folder (str): Path to output folder for processed images
        """
        self.input_folder = Path(input_folder)
        self.output_folder = Path(output_folder)
        
        # Create folders if they don't exist
        self.input_folder.mkdir(exist_ok=True)
        self.output_folder.mkdir(exist_ok=True)
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Supported image extensions
        self.supported_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
    
    def load_image(self, image_path: str) -> Optional[np.ndarray]:
        """
        Load an image from the given path.
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            np.ndarray: Loaded image or None if failed
        """
        try:
            image = cv2.imread(str(image_path))
            if image is None:
                self.logger.error(f"Failed to load image: {image_path}")
                return None
            return image
        except Exception as e:
            self.logger.error(f"Error loading image {image_path}: {e}")
            return None
    
    def save_image(self, image: np.ndarray, output_path: str) -> bool:
        """
        Save an image to the given path.
        
        Args:
            image (np.ndarray): Image to save
            output_path (str): Path where to save the image
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            cv2.imwrite(str(output_path), image)
            self.logger.info(f"Saved image: {output_path}")
            return True
        except Exception as e:
            self.logger.error(f"Error saving image {output_path}: {e}")
            return False
    
    def resize_image(self, image: np.ndarray, target_size: Tuple[int, int]) -> np.ndarray:
        """
        Resize image to target size while maintaining aspect ratio.
        
        Args:
            image (np.ndarray): Input image
            target_size (Tuple[int, int]): Target size (width, height)
            
        Returns:
            np.ndarray: Resized image
        """
        return cv2.resize(image, target_size, interpolation=cv2.INTER_AREA)
    
    def apply_gaussian_blur(self, image: np.ndarray, kernel_size: Tuple[int, int] = (15, 15), sigma: float = 0) -> np.ndarray:
        """
        Apply Gaussian blur to the image.
        
        Args:
            image (np.ndarray): Input image
            kernel_size (Tuple[int, int]): Kernel size for blur
            sigma (float): Standard deviation for Gaussian kernel
            
        Returns:
            np.ndarray: Blurred image
        """
        return cv2.GaussianBlur(image, kernel_size, sigma)
    
    def apply_median_blur(self, image: np.ndarray, kernel_size: int = 5) -> np.ndarray:
        """
        Apply median blur to the image (good for salt and pepper noise).
        
        Args:
            image (np.ndarray): Input image
            kernel_size (int): Kernel size for blur
            
        Returns:
            np.ndarray: Blurred image
        """
        return cv2.medianBlur(image, kernel_size)
    
    def apply_bilateral_filter(self, image: np.ndarray, d: int = 9, sigma_color: float = 75, sigma_space: float = 75) -> np.ndarray:
        """
        Apply bilateral filter (edge-preserving smoothing).
        
        Args:
            image (np.ndarray): Input image
            d (int): Diameter of pixel neighborhood
            sigma_color (float): Filter sigma in color space
            sigma_space (float): Filter sigma in coordinate space
            
        Returns:
            np.ndarray: Filtered image
        """
        return cv2.bilateralFilter(image, d, sigma_color, sigma_space)
    
    def apply_threshold(self, image: np.ndarray, threshold_value: int = 127, max_value: int = 255, 
                       threshold_type: str = "binary") -> np.ndarray:
        """
        Apply thresholding to the image.
        
        Args:
            image (np.ndarray): Input image (should be grayscale)
            threshold_value (int): Threshold value
            max_value (int): Maximum value
            threshold_type (str): Type of thresholding ("binary", "binary_inv", "trunc", "tozero", "tozero_inv")
            
        Returns:
            np.ndarray: Thresholded image
        """
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Map threshold types
        threshold_types = {
            "binary": cv2.THRESH_BINARY,
            "binary_inv": cv2.THRESH_BINARY_INV,
            "trunc": cv2.THRESH_TRUNC,
            "tozero": cv2.THRESH_TOZERO,
            "tozero_inv": cv2.THRESH_TOZERO_INV
        }
        
        thresh_type = threshold_types.get(threshold_type, cv2.THRESH_BINARY)
        _, thresholded = cv2.threshold(gray, threshold_value, max_value, thresh_type)
        return thresholded
    
    def apply_adaptive_threshold(self, image: np.ndarray, max_value: int = 255, 
                               adaptive_method: str = "gaussian", threshold_type: str = "binary",
                               block_size: int = 11, c: int = 2) -> np.ndarray:
        """
        Apply adaptive thresholding to the image.
        
        Args:
            image (np.ndarray): Input image (should be grayscale)
            max_value (int): Maximum value
            adaptive_method (str): Adaptive method ("mean", "gaussian")
            threshold_type (str): Threshold type ("binary", "binary_inv")
            block_size (int): Block size for adaptive threshold
            c (int): Constant subtracted from mean
            
        Returns:
            np.ndarray: Thresholded image
        """
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Map adaptive methods
        adaptive_methods = {
            "mean": cv2.ADAPTIVE_THRESH_MEAN_C,
            "gaussian": cv2.ADAPTIVE_THRESH_GAUSSIAN_C
        }
        
        # Map threshold types
        threshold_types = {
            "binary": cv2.THRESH_BINARY,
            "binary_inv": cv2.THRESH_BINARY_INV
        }
        
        adaptive_method_val = adaptive_methods.get(adaptive_method, cv2.ADAPTIVE_THRESH_GAUSSIAN_C)
        threshold_type_val = threshold_types.get(threshold_type, cv2.THRESH_BINARY)
        
        return cv2.adaptiveThreshold(gray, max_value, adaptive_method_val, threshold_type_val, block_size, c)
    
    def apply_morphological_operations(self, image: np.ndarray, operation: str = "erosion", 
                                     kernel_size: Tuple[int, int] = (3, 3), iterations: int = 1) -> np.ndarray:
        """
        Apply morphological operations to the image.
        
        Args:
            image (np.ndarray): Input image
            operation (str): Operation type ("erosion", "dilation", "opening", "closing")
            kernel_size (Tuple[int, int]): Kernel size
            iterations (int): Number of iterations
            
        Returns:
            np.ndarray: Processed image
        """
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
        
        operations = {
            "erosion": cv2.erode,
            "dilation": cv2.dilate,
            "opening": lambda img, kernel, iterations: cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel),
            "closing": lambda img, kernel, iterations: cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)
        }
        
        if operation in operations:
            return operations[operation](image, kernel, iterations)
        else:
            return image
    
    def apply_noise_removal(self, image: np.ndarray, method: str = "median", **kwargs) -> np.ndarray:
        """
        Apply noise removal techniques.
        
        Args:
            image (np.ndarray): Input image
            method (str): Noise removal method ("median", "gaussian", "bilateral")
            **kwargs: Additional parameters for the specific method
            
        Returns:
            np.ndarray: Denoised image
        """
        methods = {
            "median": lambda img: self.apply_median_blur(img, kwargs.get('kernel_size', 5)),
            "gaussian": lambda img: self.apply_gaussian_blur(img, kwargs.get('kernel_size', (5, 5)), kwargs.get('sigma', 0)),
            "bilateral": lambda img: self.apply_bilateral_filter(img, kwargs.get('d', 9), 
                                                              kwargs.get('sigma_color', 75), 
                                                              kwargs.get('sigma_space', 75))
        }
        
        if method in methods:
            return methods[method](image)
        else:
            return image
    
    def apply_edge_detection(self, image: np.ndarray, method: str = "canny", **kwargs) -> np.ndarray:
        """
        Apply edge detection techniques.
        
        Args:
            image (np.ndarray): Input image
            method (str): Edge detection method ("canny", "sobel", "laplacian")
            **kwargs: Additional parameters for the specific method
            
        Returns:
            np.ndarray: Edge detected image
        """
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        if method == "canny":
            low_threshold = kwargs.get('low_threshold', 50)
            high_threshold = kwargs.get('high_threshold', 150)
            return cv2.Canny(gray, low_threshold, high_threshold)
        
        elif method == "sobel":
            dx = kwargs.get('dx', 1)
            dy = kwargs.get('dy', 1)
            ksize = kwargs.get('ksize', 3)
            sobel = cv2.Sobel(gray, cv2.CV_64F, dx, dy, ksize=ksize)
            return np.uint8(np.absolute(sobel))
        
        elif method == "laplacian":
            ksize = kwargs.get('ksize', 3)
            laplacian = cv2.Laplacian(gray, cv2.CV_64F, ksize=ksize)
            return np.uint8(np.absolute(laplacian))
        
        else:
            return gray
    
    def apply_histogram_equalization(self, image: np.ndarray) -> np.ndarray:
        """
        Apply histogram equalization to improve contrast.
        
        Args:
            image (np.ndarray): Input image
            
        Returns:
            np.ndarray: Equalized image
        """
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        return cv2.equalizeHist(gray)
    
    def apply_color_filter(self, image: np.ndarray, filter_type: str = "grayscale") -> np.ndarray:
        """
        Apply color filters to the image.
        
        Args:
            image (np.ndarray): Input image
            filter_type (str): Filter type ("grayscale", "sepia", "invert")
            
        Returns:
            np.ndarray: Filtered image
        """
        if filter_type == "grayscale":
            return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        elif filter_type == "sepia":
            # Create sepia filter
            sepia_filter = np.array([[0.393, 0.769, 0.189],
                                   [0.349, 0.686, 0.168],
                                   [0.272, 0.534, 0.131]])
            sepia_image = cv2.transform(image, sepia_filter)
            return np.clip(sepia_image, 0, 255).astype(np.uint8)
        
        elif filter_type == "invert":
            return cv2.bitwise_not(image)
        
        else:
            return image
    
    # ========================= Unit-2: Shapes and Regions =========================
    def label_and_count_objects(self, image: np.ndarray, threshold_value: int = 127,
                                min_area: int = 50) -> Tuple[np.ndarray, dict]:
        """
        Perform connected components labeling on a binary image and draw bounding boxes.
        Returns an annotated BGR image and stats.
        """
        # Ensure grayscale then binarize
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        _, binary = cv2.threshold(gray, threshold_value, 255, cv2.THRESH_BINARY)
        
        # Connected components with statistics
        num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(binary, connectivity=8)
        annotated = image.copy() if len(image.shape) == 3 else cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        count = 0
        objects = []
        for idx in range(1, num_labels):  # skip background 0
            x, y, w, h, area = stats[idx]
            if area < min_area:
                continue
            cx, cy = centroids[idx]
            cv2.rectangle(annotated, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.circle(annotated, (int(cx), int(cy)), 3, (0, 0, 255), -1)
            count += 1
            objects.append({
                'label': idx,
                'bbox': (int(x), int(y), int(w), int(h)),
                'area': int(area),
                'centroid': (float(cx), float(cy))
            })
        summary = {'num_objects': count, 'objects': objects}
        return annotated, summary
    
    # ========================= Unit-3: Hough Transform =========================
    def detect_hough_lines(self, image: np.ndarray, rho: float = 1.0, theta: float = np.pi/180,
                           threshold: int = 150, min_line_length: int = 50, max_line_gap: int = 10) -> np.ndarray:
        """
        Detect straight lines using Probabilistic Hough Transform and draw them.
        """
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        edges = cv2.Canny(gray, 50, 150)
        lines = cv2.HoughLinesP(edges, rho, theta, threshold,
                                minLineLength=min_line_length, maxLineGap=max_line_gap)
        output = image.copy() if len(image.shape) == 3 else cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        if lines is not None:
            for line in lines:
                x1, y1, x2, y2 = line[0]
                cv2.line(output, (x1, y1), (x2, y2), (0, 0, 255), 2)
        return output
    
    def detect_hough_circles(self, image: np.ndarray, dp: float = 1.2, minDist: float = 30,
                              param1: float = 100, param2: float = 30,
                              minRadius: int = 0, maxRadius: int = 0) -> np.ndarray:
        """
        Detect circles using Hough Circle Transform and draw them.
        """
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        gray_blur = cv2.medianBlur(gray, 5)
        circles = cv2.HoughCircles(gray_blur, cv2.HOUGH_GRADIENT, dp, minDist,
                                   param1=param1, param2=param2,
                                   minRadius=minRadius, maxRadius=maxRadius)
        output = image.copy() if len(image.shape) == 3 else cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        if circles is not None:
            circles = np.uint16(np.around(circles))
            for x, y, r in circles[0, :]:
                cv2.circle(output, (x, y), r, (0, 255, 0), 2)
                cv2.circle(output, (x, y), 2, (0, 0, 255), 3)
        return output
    
    # ========================= Unit-4: Vision and Motion =========================
    def compute_optical_flow(self, prev_image: np.ndarray, next_image: np.ndarray,
                              method: str = 'farneback') -> np.ndarray:
        """
        Compute dense optical flow and return a color visualization (HSV mapping).
        """
        if len(prev_image.shape) == 3:
            prev_gray = cv2.cvtColor(prev_image, cv2.COLOR_BGR2GRAY)
        else:
            prev_gray = prev_image
        if len(next_image.shape) == 3:
            next_gray = cv2.cvtColor(next_image, cv2.COLOR_BGR2GRAY)
        else:
            next_gray = next_image
        
        if method == 'farneback':
            flow = cv2.calcOpticalFlowFarneback(prev_gray, next_gray, None,
                                                pyr_scale=0.5, levels=3, winsize=15,
                                                iterations=3, poly_n=5, poly_sigma=1.2, flags=0)
            magnitude, angle = cv2.cartToPolar(flow[..., 0], flow[..., 1])
            hsv = np.zeros((prev_gray.shape[0], prev_gray.shape[1], 3), dtype=np.uint8)
            hsv[..., 1] = 255
            hsv[..., 0] = (angle * 180 / np.pi / 2).astype(np.uint8)
            hsv[..., 2] = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
            return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        else:
            # Fallback: visualize frame difference
            diff = cv2.absdiff(prev_gray, next_gray)
            return cv2.cvtColor(diff, cv2.COLOR_GRAY2BGR)
    
    # ========================= Unit-5: Applications =========================
    def detect_faces(self, image: np.ndarray, scaleFactor: float = 1.1, minNeighbors: int = 5,
                     minSize: Tuple[int, int] = (30, 30)) -> np.ndarray:
        """
        Detect faces using Haar cascades and draw bounding boxes.
        """
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(gray, scaleFactor=scaleFactor,
                                              minNeighbors=minNeighbors, minSize=minSize)
        output = image.copy() if len(image.shape) == 3 else cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        for (x, y, w, h) in faces:
            cv2.rectangle(output, (x, y), (x + w, y + h), (255, 0, 0), 2)
        return output
    
    def get_image_files(self) -> List[Path]:
        """
        Get all supported image files from the input folder.
        
        Returns:
            List[Path]: List of image file paths
        """
        image_files = []
        if self.input_folder.exists():
            for file_path in self.input_folder.iterdir():
                if file_path.is_file() and file_path.suffix.lower() in self.supported_extensions:
                    image_files.append(file_path)
        return image_files
    
    def process_single_image(self, image_path: Path, operations: List[dict], 
                           output_size: Optional[Tuple[int, int]] = None) -> bool:
        """
        Process a single image with the specified operations.
        
        Args:
            image_path (Path): Path to the input image
            operations (List[dict]): List of operations to apply
            output_size (Optional[Tuple[int, int]]): Target output size
            
        Returns:
            bool: True if successful, False otherwise
        """
        # Load image
        image = self.load_image(str(image_path))
        if image is None:
            return False
        
        original_size = (image.shape[1], image.shape[0])
        
        # Apply operations
        for operation in operations:
            op_name = operation.get('name', '')
            params = operation.get('params', {})
            
            try:
                if op_name == 'gaussian_blur':
                    image = self.apply_gaussian_blur(image, **params)
                elif op_name == 'median_blur':
                    image = self.apply_median_blur(image, **params)
                elif op_name == 'bilateral_filter':
                    image = self.apply_bilateral_filter(image, **params)
                elif op_name == 'threshold':
                    image = self.apply_threshold(image, **params)
                elif op_name == 'adaptive_threshold':
                    image = self.apply_adaptive_threshold(image, **params)
                elif op_name == 'morphological':
                    image = self.apply_morphological_operations(image, **params)
                elif op_name == 'noise_removal':
                    image = self.apply_noise_removal(image, **params)
                elif op_name == 'edge_detection':
                    image = self.apply_edge_detection(image, **params)
                elif op_name == 'histogram_equalization':
                    image = self.apply_histogram_equalization(image)
                elif op_name == 'color_filter':
                    image = self.apply_color_filter(image, **params)
                elif op_name == 'connected_components':
                    image, _ = self.label_and_count_objects(image, **params)
                elif op_name == 'hough_lines':
                    image = self.detect_hough_lines(image, **params)
                elif op_name == 'hough_circles':
                    image = self.detect_hough_circles(image, **params)
                elif op_name == 'face_detection':
                    image = self.detect_faces(image, **params)
                elif op_name == 'optical_flow':
                    next_path = params.get('next_image_path')
                    if next_path:
                        next_img = self.load_image(str(next_path))
                        if next_img is not None:
                            image = self.compute_optical_flow(image, next_img)
                        else:
                            self.logger.warning('optical_flow: next image failed to load, skipping')
                    else:
                        self.logger.warning('optical_flow requires next_image_path; skipping')
                else:
                    self.logger.warning(f"Unknown operation: {op_name}")
                    
            except Exception as e:
                self.logger.error(f"Error applying operation {op_name}: {e}")
                return False
        
        # Resize if specified
        if output_size:
            image = self.resize_image(image, output_size)
        else:
            # Maintain original size
            image = self.resize_image(image, original_size)
        
        # Save processed image
        output_path = self.output_folder / f"processed_{image_path.name}"
        return self.save_image(image, str(output_path))
    
    def process_all_images(self, operations: List[dict], output_size: Optional[Tuple[int, int]] = None) -> dict:
        """
        Process all images in the input folder with the specified operations.
        
        Args:
            operations (List[dict]): List of operations to apply
            output_size (Optional[Tuple[int, int]]): Target output size
            
        Returns:
            dict: Processing results
        """
        image_files = self.get_image_files()
        results = {
            'total_images': len(image_files),
            'processed': 0,
            'failed': 0,
            'errors': []
        }
        
        self.logger.info(f"Found {len(image_files)} images to process")
        
        for image_path in image_files:
            self.logger.info(f"Processing: {image_path.name}")
            
            if self.process_single_image(image_path, operations, output_size):
                results['processed'] += 1
            else:
                results['failed'] += 1
                results['errors'].append(str(image_path))
        
        self.logger.info(f"Processing complete: {results['processed']} successful, {results['failed']} failed")
        return results 