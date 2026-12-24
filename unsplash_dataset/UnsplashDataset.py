from pathlib import Path
import pandas as pd
import requests
from PIL import Image, ImageOps
from io import BytesIO
from tqdm import tqdm

# ------------------------------------------------
# CONFIGURATION
# ------------------------------------------------

TSV_FILE = Path("unsplash_dataset/photos.tsv000")
OUTPUT_DIR = Path("dataset")

MAX_IMAGES = 5000
MIN_WIDTH = 1000
MIN_HEIGHT = 700

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------
# READ METADATA
# ------------------------------------------------

if not TSV_FILE.exists():
    raise FileNotFoundError(f"TSV file not found: {TSV_FILE}")

df = pd.read_csv(TSV_FILE, sep="\t")

print("Available columns:")
print(df.columns.tolist())

# Check required columns
required = ["photo_id", "photo_image_url"]

for column in required:
    if column not in df.columns:
        raise ValueError(
            f"Missing column: {column}. "
            "Check the actual TSV column names."
        )

# ------------------------------------------------
# FILTER IMAGES BY RESOLUTION
# ------------------------------------------------

if "photo_width" in df.columns and "photo_height" in df.columns:
    df = df[
        (df["photo_width"] >= MIN_WIDTH) &
        (df["photo_height"] >= MIN_HEIGHT)
    ]

# Select a subset
df = df.head(MAX_IMAGES)

print(f"\nImages selected: {len(df)}")

# ------------------------------------------------
# DOWNLOAD IMAGES
# ------------------------------------------------

session = requests.Session()

success = 0
failed = 0

for _, row in tqdm(df.iterrows(), total=len(df)):

    photo_id = str(row["photo_id"])
    url = row["photo_image_url"]

    output_path = OUTPUT_DIR / f"{photo_id}.png"

    if output_path.exists():
        success += 1
        continue

    try:
        response = session.get(url, timeout=30)
        response.raise_for_status()

        image = Image.open(BytesIO(response.content))

        # Correct image orientation using EXIF
        image = ImageOps.exif_transpose(image)

        # Convert to standard RGB
        image = image.convert("RGB")

        image.save(output_path, format="PNG")

        success += 1

    except Exception as error:
        failed += 1
        print(f"\nFailed to download {photo_id}: {error}")

print("\nDownload completed!")
print(f"Successfully available: {success}")
print(f"Failed: {failed}")
print(f"Output folder: {OUTPUT_DIR.resolve()}")
