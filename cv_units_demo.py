#!/usr/bin/env python3
"""
Computer Vision Units Demo
- Unit-2: Connected components (object labeling & counting)
- Unit-3: Hough line and circle detection
- Unit-4: Optical flow (Farneback)
- Unit-5: Face detection (Haar cascades)

Outputs saved to unit_demos/.
"""

from pathlib import Path
import cv2
from image_processor import ImageProcessor


def main():
    processor = ImageProcessor()
    out_dir = Path('unit_demos')
    out_dir.mkdir(exist_ok=True)

    # Gather images
    images = processor.get_image_files()
    if not images:
        print("No images found in input/. Please add images and retry.")
        return

    img1_path = images[0]
    img2_path = images[1] if len(images) > 1 else images[0]

    img1 = processor.load_image(str(img1_path))
    img2 = processor.load_image(str(img2_path))
    if img1 is None or img2 is None:
        print("Failed to load sample images.")
        return

    print(f"Using: {img1_path.name} (and {img2_path.name} for optical flow)")

    # Unit-2: Shapes and Regions — Connected Components
    cc_img, cc_stats = processor.label_and_count_objects(img1, threshold_value=127, min_area=100)
    cv2.imwrite(str(out_dir / 'unit2_connected_components.jpg'), cc_img)
    with open(out_dir / 'unit2_connected_components.txt', 'w', encoding='utf-8') as f:
        f.write(f"Objects detected: {cc_stats['num_objects']}\n")
        for obj in cc_stats['objects']:
            f.write(f"label={obj['label']} area={obj['area']} bbox={obj['bbox']} centroid={obj['centroid']}\n")
    print("Saved Unit-2 outputs.")

    # Unit-3: Hough Transform — Lines and Circles
    lines_img = processor.detect_hough_lines(img1)
    cv2.imwrite(str(out_dir / 'unit3_hough_lines.jpg'), lines_img)

    circles_img = processor.detect_hough_circles(img1)
    cv2.imwrite(str(out_dir / 'unit3_hough_circles.jpg'), circles_img)
    print("Saved Unit-3 outputs.")

    # Unit-4: Vision and Motion — Optical Flow
    flow_img = processor.compute_optical_flow(img1, img2, method='farneback')
    cv2.imwrite(str(out_dir / 'unit4_optical_flow.jpg'), flow_img)
    print("Saved Unit-4 outputs.")

    # Unit-5: Applications — Face Detection
    faces_img = processor.detect_faces(img1)
    cv2.imwrite(str(out_dir / 'unit5_face_detection.jpg'), faces_img)
    print("Saved Unit-5 outputs.")

    print(f"\nAll outputs saved to: {out_dir.resolve()}")


if __name__ == '__main__':
    main()
