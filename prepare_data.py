import os
import shutil
import random
import zipfile
import subprocess
import pandas as pd

# ---------------------------
# CONFIG
# ---------------------------
DATASET_ID = "lazuardinfl/honeybee-vs-bumblebee"  # Kaggle dataset ID
RAW_DIR = r"./data/datasets"       # folder for raw images & labels
OUTPUT_DIR = r"./data/processed"         # final train/val/test folder
SPLIT = (0.7, 0.15, 0.15)                         # train/val/test split
LABEL_MAP = {1.0: "honeybee", 0.0: "bumblebee"}   # numeric to class name

# ---------------------------
# FUNCTIONS
# ---------------------------
def download_kaggle_dataset():
    """Download dataset from Kaggle if RAW_DIR is missing or empty"""
    if os.path.exists(RAW_DIR) and os.listdir(RAW_DIR):
        print("Raw dataset already exists. Skipping download.")
        return
    os.makedirs(RAW_DIR, exist_ok=True)
    print("Downloading dataset from Kaggle...")
    subprocess.run(f"kaggle datasets download -d {DATASET_ID} -p {RAW_DIR} --force", shell=True, check=True)

def unzip_dataset():
    """Unzip all zip files in RAW_DIR and avoid nested folders"""
    for file in os.listdir(RAW_DIR):
        if file.endswith(".zip"):
            print(f"Unzipping {file}...")
            zip_path = os.path.join(RAW_DIR, file)

            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                for member in zip_ref.namelist():
                    # Remove top-level folder (e.g., "datasets/")
                    parts = member.split("/", 1)
                    if len(parts) > 1:
                        member_path = parts[1]
                    else:
                        member_path = parts[0]

                    if member_path:  # avoid empty names
                        target_path = os.path.join(RAW_DIR, member_path)

                        # Create folders if needed
                        if member.endswith("/"):
                            os.makedirs(target_path, exist_ok=True)
                        else:
                            os.makedirs(os.path.dirname(target_path), exist_ok=True)
                            with zip_ref.open(member) as source, open(target_path, "wb") as target:
                                shutil.copyfileobj(source, target)

            os.remove(zip_path)

def organize_dataset():
    """Create train/val/test folders and copy images based on labels.csv"""
    csv_path = os.path.join(RAW_DIR, "labels.csv")
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"labels.csv not found in {RAW_DIR}")

    df = pd.read_csv(csv_path)
    print(f"Total images in CSV: {len(df)}")

    # Shuffle dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    # Clear old OUTPUT_DIR if exists
    if os.path.exists(OUTPUT_DIR):
        shutil.rmtree(OUTPUT_DIR)

    # Create class folders
    for split_name in ["train", "val", "test"]:
        for cls in LABEL_MAP.values():
            os.makedirs(os.path.join(OUTPUT_DIR, split_name, cls), exist_ok=True)

    # Split dataset
    train_end = int(SPLIT[0] * len(df))
    val_end = train_end + int(SPLIT[1] * len(df))
    splits = {
        "train": df[:train_end],
        "val": df[train_end:val_end],
        "test": df[val_end:]
    }

    # Copy images to correct folders
    missing = 0
    for split_name, split_df in splits.items():
        for _, row in split_df.iterrows():
            img_id = str(int(row['id']))  # fix float -> int
            label = LABEL_MAP[row['genus']]
            src = os.path.join(RAW_DIR, f"{img_id}.jpg")
            dst = os.path.join(OUTPUT_DIR, split_name, label, f"{img_id}.jpg")
            if os.path.exists(src):
                shutil.copy(src, dst)
            else:
                missing += 1
    if missing:
        print(f" Warning: {missing} images were missing and skipped.")

# ---------------------------
# MAIN
# ---------------------------
def main():
    download_kaggle_dataset()
    unzip_dataset()
    organize_dataset()
    print("Dataset is ready in the 'data' folder!")

if __name__ == "__main__":
    main()