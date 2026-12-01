import numpy as np
from PIL import Image
import glob
import os

def stretch_contrast(data):
    data = data.astype(np.float64)          
    lo, hi = data.min(), data.max()

    if hi == lo:
        return np.zeros_like(data, dtype=np.uint8)

    stretched = (data - lo) / (hi - lo) * 255.0
    return np.clip(np.round(stretched), 0, 255).astype(np.uint8)

def process_file(path):
    img = Image.open(path)
    data = np.array(img)

    print(f"{os.path.basename(path)}: "
          f"shape={data.shape}, dtype={data.dtype}, "
          f"min={data.min()}, max={data.max()}")

    updated = stretch_contrast(data)
    base, _ = os.path.splitext(path)
    out_path = base.replace("_raw", "_stretched") + ".png"
    Image.fromarray(updated).save(out_path)
    print(f"  -> {out_path} (min=0, max=255)")

if __name__ == "__main__":
    for file_path in sorted(glob.glob("lunar*_raw.jpg")):
        process_file(file_path)