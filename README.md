
# Shift-and-Add Optimization for Constant Multiplication in MIPS-Based Image Processing

**Nile University | Electronics and Computer Engineering Department**  
**Course:** ECE342 – Computer Organization  
**Academic Term:** Fall 2026

---

## 1. Project Overview

This project investigates the performance of alternative arithmetic implementations for constant multiplication in MIPS32 assembly language, using image processing as an experimental application.

The study compares three implementation approaches:

- **MUL:** Direct multiplication instructions.
- **Shift + ADD:** Replacing multiplication with combinations of bitwise shifts and additions.
- **Shift + ADD + SUB:** Using shifts, additions, and subtractions to implement constant multiplication.

The approaches are evaluated through several image-processing operations, with Python serving as the reference implementation for output generation and correctness verification.

The main objective is to investigate the trade-off between instruction count and execution performance, determining whether replacing multiplication instructions with shift-based arithmetic provides measurable advantages.

## 2. Research Objectives

The project aims to:

- Implement image-processing operations using Python and MIPS32 assembly.
- Explore alternative implementations of constant multiplication.
- Compare instruction counts and simulated execution cycles.
- Verify assembly outputs against Python reference results.
- Analyze the performance trade-offs between multiplication and shift-based arithmetic.
- Identify the most efficient implementation approach for the selected operations.

## 3. Image Processing Operations

The project covers four fundamental image-processing operations:

| Operation | Description |
|---|---|
| Gaussian Blur (3×3) | Smooths images using a weighted neighborhood average. |
| Sharpening (3×3) | Enhances edges and image details. |
| Gaussian Blur (5×5) | Applies a larger Gaussian smoothing kernel. |
| RGB to Grayscale | Converts color images into grayscale using integer-weighted coefficients. |

These operations provide different computational characteristics for evaluating constant multiplication strategies.

## 4. Implementation Approaches

### Python Reference Implementation

Python is used to generate reference image-processing outputs and prepare pixel data for the assembly implementations.

The implementation uses:

- Python 3
- NumPy
- Pillow (PIL)
- pathlib
- OpenPyXL

The processing pipeline includes image loading, preprocessing, filtering, and exporting results.

### MIPS32 Assembly Implementation

The corresponding image-processing operations are implemented using three arithmetic strategies:

| Implementation | Approach |
|---|---|
| MUL | Direct multiplication |
| Shift + ADD | Bitwise shifts and additions |
| Shift + ADD + SUB | Bitwise shifts, additions, and subtractions |

The implementations are evaluated using MIPS32 assembly language and the MARS and QtSPIM simulators.

## 5. Dataset

The project uses an image collection of approximately **5,000 images** from multiple sources to provide a variety of visual characteristics and testing scenarios.

The collection includes:

- **Unsplash Dataset Lite:** Professional photographic images.
- **Additional image collections:** Images used for extended testing.
- **Synthetic images:** 50 generated samples obtained using Comfy.org.

The dataset includes different subjects, textures, color distributions, lighting conditions, and image structures.

### Image Preprocessing

Images are standardized before processing to ensure consistency across experiments.

The preprocessing pipeline includes:

- Image loading and format validation.
- RGB and grayscale identification.
- Resizing to 128 × 128 pixels using Pillow's LANCZOS resampling.
- Standardization of pixel representations.
- Exporting standardized images for subsequent processing.

Supported input formats include PNG, JPG, JPEG, BMP, TIF, and TIFF.

## 6. Experimental Methodology

The project follows a comparative experimental workflow:

1. **Dataset Preparation:** Collect and organize the selected image datasets.
2. **Image Preprocessing:** Standardize image dimensions and pixel representations.
3. **Python Processing:** Apply the selected image-processing operations and generate reference outputs.
4. **Assembly Implementation:** Execute the corresponding operations using the three arithmetic strategies.
5. **Correctness Verification:** Compare assembly-generated outputs against Python reference outputs.
6. **Performance Evaluation:** Examine instruction counts and simulated execution cycles.
7. **Results Analysis:** Compare the implementations and evaluate their computational efficiency.

### Correctness Verification

Python-generated outputs serve as the reference for validating the MIPS32 implementations.

Verification includes visual comparison and pixel-by-pixel equality checks to assess whether the alternative arithmetic implementations produce equivalent results.

### Performance Metrics

The primary metrics considered are:

| Metric | Purpose |
|---|---|
| Instruction Count | Evaluates the number of executed instructions. |
| Execution Cycles | Evaluates simulated execution performance. |

The measurements are used to investigate the relationship between instruction count and execution performance.

Simulator measurements are treated as experimental results rather than direct representations of physical processor performance.

## 7. Repository Structure

The repository is organized into dataset, processing, and output directories.

```text
ECE342_ComputerOrg/
│
├── dataset/
│   └── Main image dataset
│
├── extra_dataset/
│   └── Additional images for extended testing
│
├── output/
│   ├── filtered/
│   │   └── Filtered PNG images
│   │
│   ├── original/
│   │   └── Standardized original images
│   │
│   ├── arrays/
│   │   └── CSV pixel arrays
│   │
│   └── dataset_results.xlsx
│
├── unsplash_dataset/
│   ├── UnsplashDataset.py
│   └── photos.tsv000
│
├── ECE342_Project.py
│
├── README.md
│
└── MIPS assembly and simulator files
```

### Main Components

| Component | Description |
|---|---|
| `ECE342_Project.py` | Main Python image-processing script. |
| `UnsplashDataset.py` | Unsplash image downloading and metadata processing utility. |
| `photos.tsv000` | Unsplash dataset metadata. |
| `dataset/` | Main image dataset. |
| `extra_dataset/` | Additional testing images. |
| `output/` | Generated images, pixel arrays, and Excel results. |

The `output/arrays/` directory is generated automatically during Python processing.

## 8. Generated Outputs

The Python implementation generates the following outputs:

- **Original Images:** Standardized input images.
- **Filtered Images:** PNG outputs from the selected image-processing operations.
- **CSV Pixel Arrays:** Numerical pixel matrices for assembly processing and verification.
- **Excel Workbook:** A summary of image-processing results and a structure for organizing benchmark data.

The Excel workbook is named `dataset_results.xlsx` and contains the following worksheets:

- `Dataset Summary`
- `Benchmark Results`

## 9. Installation and Execution

### Requirements

- Python 3
- NumPy
- Pillow
- OpenPyXL

### Install Dependencies

Install the required Python packages:

```bash
pip install numpy pillow openpyxl
```

### Run the Python Implementation

From the repository root directory:

```bash
python ECE342_Project.py
```

The script processes supported images found in the configured `dataset/` directory and generates the corresponding outputs inside `output/`.

### MIPS32 Execution

The assembly implementations are designed for execution using:

- MARS MIPS Simulator
- QtSPIM

Execution instructions and additional documentation are maintained alongside the assembly implementations.

## 10. Experimental Results

The experimental results are used to compare the three arithmetic implementation strategies across the selected image-processing operations.

The analysis focuses on:

- Instruction count comparisons.
- Simulated execution-cycle comparisons.
- Output correctness.
- Performance differences between multiplication and shift-based implementations.

Results and visual comparisons are documented as the experimental analysis progresses.

## 11. Team Members

**Nile University – Electronics and Computer Engineering Department**

- Farah Yehia
- Sara Kamel
- Sondos Ahmed
- Salma Amr
- Athar Nassar

**Course:** ECE342 – Computer Organization  
**Academic Term:** Fall 2026

## 12. References and Documentation

- **Unsplash Dataset:** https://unsplash.com/data
- **NumPy Documentation:** https://numpy.org/doc/
- **Pillow Documentation:** https://pillow.readthedocs.io/
- **OpenPyXL Documentation:** https://openpyxl.readthedocs.io/
- **Python Documentation:** https://docs.python.org/3/
- **MARS MIPS Simulator:** https://computerscience.missouristate.edu/mars-mips-simulator.htm
- **QtSPIM Official Website:** https://spimsimulator.sourceforge.net/

## 13. License and Dataset Usage

The repository license and dataset redistribution permissions are subject to confirmation.

Third-party datasets and image collections remain subject to their respective licensing, attribution, and usage requirements.
