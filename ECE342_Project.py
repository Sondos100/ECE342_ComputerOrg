
"""
Image Processing Project
Computer Organization - Fall 2026

Processes a dataset using:
F1: Gaussian 3x3
F2: Sharpen 3x3
F3: Gaussian 5x5
F4: RGB to Grayscale

All images are resized to 128x128 pixels.
Results are exported as PNG images and an Excel workbook.
Pixel arrays are exported to Excel for MIPS implementation.
"""

from pathlib import Path

import numpy as np
from PIL import Image
from openpyxl import Workbook
from openpyxl.drawing.image import Image as ExcelImage
from openpyxl.styles import Font, PatternFill, Alignment


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

DATASET_DIR = Path("dataset")
OUTPUT_DIR = Path("output")

ORIGINAL_DIR = OUTPUT_DIR / "original"
FILTERED_DIR = OUTPUT_DIR / "filtered"

IMAGE_SIZE = (128, 128)

EXCEL_FILE = OUTPUT_DIR / "dataset_results.xlsx"

SUPPORTED_FORMATS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}


# ============================================================
# 2. FILTER DEFINITIONS
# ============================================================

GAUSSIAN_3 = np.array([
    [1, 2, 1],
    [2, 4, 2],
    [1, 2, 1]
], dtype=np.int32)

SHARPEN = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
], dtype=np.int32)

GAUSSIAN_5 = np.array([
    [1,  4,  6,  4, 1],
    [4, 16, 24, 16, 4],
    [6, 24, 36, 24, 6],
    [4, 16, 24, 16, 4],
    [1,  4,  6,  4, 1]
], dtype=np.int32)


# ============================================================
# 3. IMAGE LOADING AND PREPROCESSING
# ============================================================

def load_image(path):
    """Load an image, identify its type, and resize it to 128x128."""

    image = Image.open(path)

    # Detect genuinely grayscale images, including RGB-encoded
    # images whose three color channels are identical.
    grayscale = image.mode in ("1", "L", "I", "I;16", "F")

    if not grayscale:
        rgb = np.array(image.convert("RGB"), dtype=np.uint8)
        grayscale = np.array_equal(rgb[:, :, 0], rgb[:, :, 1]) and \
                    np.array_equal(rgb[:, :, 1], rgb[:, :, 2])

    if grayscale:
        image = image.convert("L")
    else:
        image = image.convert("RGB")

    # Standardize the dimensions of every input image.
    image = image.resize(IMAGE_SIZE, Image.Resampling.LANCZOS)

    pixels = np.array(image, dtype=np.uint8)

    return pixels, grayscale


# ============================================================
# 4. IMAGE FILTERING
# ============================================================

def apply_convolution(image, kernel, divisor):
    """Apply a 2D convolution using edge replication."""

    height, width = image.shape
    kernel_size = kernel.shape[0]
    padding = kernel_size // 2

    # Replicate edge pixels to preserve image dimensions.
    padded = np.pad(image, padding, mode="edge")

    result = np.zeros((height, width), dtype=np.int32)

    for y in range(height):
        for x in range(width):

            region = padded[
                y:y + kernel_size,
                x:x + kernel_size
            ]

            value = np.sum(region.astype(np.int32) * kernel)

            # Integer division matches the project convention.
            result[y, x] = value // divisor

    # Keep all pixel values within the valid 8-bit range.
    return np.clip(result, 0, 255).astype(np.uint8)


def gaussian_3x3(image):
    return apply_convolution(image, GAUSSIAN_3, 16)


def sharpen_3x3(image):
    return apply_convolution(image, SHARPEN, 1)


def gaussian_5x5(image):
    return apply_convolution(image, GAUSSIAN_5, 256)


def rgb_to_grayscale(image):
    """Convert RGB pixels using integer-weighted coefficients."""

    rgb = image.astype(np.int32)

    red = rgb[:, :, 0]
    green = rgb[:, :, 1]
    blue = rgb[:, :, 2]

    gray = (77 * red + 150 * green + 29 * blue) >> 8

    return gray.astype(np.uint8)


# ============================================================
# 5. IMAGE AND ARRAY EXPORT
# ============================================================

def save_image(pixels, path):
    """Save a pixel array as a PNG image."""

    Image.fromarray(pixels).save(path)


def write_array(sheet, pixels, start_row, start_col, title):
    """Write a 2D or RGB pixel array into Excel as numeric cells."""

    sheet.cell(start_row, start_col, title).font = Font(bold=True)

    if pixels.ndim == 2:
        arrays = [("Pixel Values", pixels)]
    else:
        arrays = [
            ("Red Channel", pixels[:, :, 0]),
            ("Green Channel", pixels[:, :, 1]),
            ("Blue Channel", pixels[:, :, 2])
        ]

    for channel_index, (channel_name, array) in enumerate(arrays):

        # Leave two empty columns between consecutive channels.
        col = start_col + channel_index * (array.shape[1] + 2)

        sheet.cell(
            start_row + 1,
            col,
            channel_name
        ).font = Font(bold=True)

        for y in range(array.shape[0]):
            for x in range(array.shape[1]):
                sheet.cell(
                    start_row + 2 + y,
                    col + x,
                    int(array[y, x])
                )


def add_preview(sheet, image_path, cell):
    """Insert an image preview into an Excel worksheet."""

    preview = ExcelImage(str(image_path))
    preview.width = 160
    preview.height = 160

    sheet.add_image(preview, cell)


# ============================================================
# 6. EXCEL WORKBOOK
# ============================================================

def create_workbook():
    """Create the results workbook and its summary sheet."""

    workbook = Workbook()
    summary = workbook.active
    summary.title = "Summary"

    headers = [
        "Image",
        "Image Type",
        "Filter",
        "Original Size",
        "Output Size",
        "Status"
    ]

    summary.append(headers)

    for cell in summary[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            start_color="404040",
            end_color="404040",
            fill_type="solid"
        )
        cell.alignment = Alignment(horizontal="center")

    return workbook, summary


def add_result_sheet(workbook, image_name, filter_name,
                     original, filtered, original_path,
                     filtered_path):
    """Add image previews and pixel arrays to a worksheet."""

    sheet_name = f"{image_name}_{filter_name}"[:31]
    sheet = workbook.create_sheet(sheet_name)

    sheet["A1"] = f"Image: {image_name}"
    sheet["A1"].font = Font(bold=True, size=14)

    sheet["A2"] = f"Filter: {filter_name}"
    sheet["A2"].font = Font(bold=True)

    # Image previews.
    sheet["A4"] = "Original Image"
    sheet["A4"].font = Font(bold=True)

    sheet["J4"] = "Filtered Image"
    sheet["J4"].font = Font(bold=True)

    add_preview(sheet, original_path, "A5")
    add_preview(sheet, filtered_path, "J5")

    # Pixel arrays.
    write_array(
        sheet,
        original,
        26,
        1,
        "Original Image Array (128x128)"
    )

    write_array(
        sheet,
        filtered,
        26,
        400,
        "Filtered Image Array (128x128)"
    )

    sheet.freeze_panes = "A26"


# ============================================================
# 7. DATASET PROCESSING
# ============================================================

def process_dataset():

    if not DATASET_DIR.exists():
        raise FileNotFoundError(
            f"Dataset folder not found: {DATASET_DIR.resolve()}"
        )

    ORIGINAL_DIR.mkdir(parents=True, exist_ok=True)
    FILTERED_DIR.mkdir(parents=True, exist_ok=True)

    workbook, summary = create_workbook()

    image_paths = sorted(
        path for path in DATASET_DIR.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_FORMATS
    )

    if not image_paths:
        raise ValueError("No supported images were found in the dataset.")

    print(f"Found {len(image_paths)} images.\n")

    processed_count = 0

    for index, path in enumerate(image_paths, start=1):

        print(f"[{index}/{len(image_paths)}] Processing {path.name}")

        original, grayscale = load_image(path)

        image_name = f"image_{index:03d}"
        image_type = "Grayscale" if grayscale else "RGB"

        # Save the standardized original image.
        original_path = ORIGINAL_DIR / f"{image_name}.png"
        save_image(original, original_path)

        # Select the applicable filters.
        if grayscale:
            filters = {
                "F1_Gaussian3x3": gaussian_3x3,
                "F2_Sharpen": sharpen_3x3,
                "F3_Gaussian5x5": gaussian_5x5
            }
        else:
            filters = {
                "F4_RGBtoGray": rgb_to_grayscale
            }

        # Apply filters and export their results.
        for filter_name, filter_function in filters.items():

            filtered = filter_function(original)

            filtered_path = (
                FILTERED_DIR / f"{image_name}_{filter_name}.png"
            )

            save_image(filtered, filtered_path)

            add_result_sheet(
                workbook,
                image_name,
                filter_name,
                original,
                filtered,
                original_path,
                filtered_path
            )

            summary.append([
                path.name,
                image_type,
                filter_name,
                "128x128",
                "128x128",
                "Completed"
            ])

            processed_count += 1

    # Format the summary sheet.
    for column in summary.columns:
        max_length = max(
            len(str(cell.value or "")) for cell in column
        )
        summary.column_dimensions[column[0].column_letter].width = (
            max_length + 4
        )

    # Save the completed workbook.
    workbook.save(EXCEL_FILE)

    print("\nProcessing completed successfully.")
    print(f"Images found: {len(image_paths)}")
    print(f"Filter results: {processed_count}")
    print(f"Excel workbook: {EXCEL_FILE.resolve()}")


# ============================================================
# 8. MAIN
# ============================================================

if __name__ == "__main__":
    process_dataset()
