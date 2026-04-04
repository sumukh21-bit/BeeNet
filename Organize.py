import pandas as pd
import shutil
import os

CSV_PATH = r"C:\BeeNet\data\datasets\datasets\labels.csv"
IMG_DIR  = r"C:\BeeNet\data\datasets\datasets"
DATA_DIR = r"C:\BeeNet\data"

# Create folder structure
for split in ["train", "val", "test"]:
    for cls in ["honeybee", "bumblebee"]:
        os.makedirs(os.path.join(DATA_DIR, split, cls), exist_ok=True)

df = pd.read_csv(CSV_PATH)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)  # shuffle

# 70/15/15 split
n = len(df)
train_end = int(0.7 * n)
val_end   = int(0.85 * n)

splits = {
    "train": df.iloc[:train_end],
    "val":   df.iloc[train_end:val_end],
    "test":  df.iloc[val_end:]
}

label_map = {1.0: "honeybee", 0.0: "bumblebee"}

moved, skipped = 0, 0
for split, subset in splits.items():
    for _, row in subset.iterrows():
        cls = label_map[row["genus"]]
        src = os.path.join(IMG_DIR, f"{int(row['id'])}.jpg")
        dst = os.path.join(DATA_DIR, split, cls, f"{int(row['id'])}.jpg")
        if os.path.exists(src):
            shutil.copy2(src, dst)
            moved += 1
        else:
            skipped += 1

print(f"Done! Moved: {moved}, Skipped: {skipped}")