import os
import shutil
import random

# ======================
# CONFIG
# ======================
DATASET_DIR = r"yel"  # dataset gốc chỉ có "train"
OUTPUT_DIR = r"filtered\yellow"  # dataset sau khi chia

# số lượng object mong muốn
TARGETS = {
    "train": {"7": 5000},
    "valid": {"7": 1200},
    "test":  {"7": 5000},
}


IMG_EXTS = [".jpg", ".png", ".jpeg"]

# ======================
def parse_label_file(path):
    counts = {}
    with open(path, "r") as f:
        for line in f:
            cls_id = line.strip().split()[0]
            counts[cls_id] = counts.get(cls_id, 0) + 1
    return counts

def find_image(img_dir, name_wo_ext):
    for ext in IMG_EXTS:
        img_path = os.path.join(img_dir, name_wo_ext + ext)
        if os.path.exists(img_path):
            return img_path
    return None

def split_dataset():
    label_dir = os.path.join(DATASET_DIR, "labels", "train")
    img_dir   = os.path.join(DATASET_DIR, "images", "train")

    label_files = [f for f in os.listdir(label_dir) if f.endswith(".txt")]
    random.shuffle(label_files)

    # target cho từng split
    target_counts = {s: TARGETS[s].copy() for s in TARGETS}
    current_counts = {s: {str(k): 0 for k in target_counts[s]} for s in target_counts}

    # iterator qua từng split
    for split in ["train", "valid", "test"]:
        out_label = os.path.join(OUTPUT_DIR, "labels", split)
        out_img   = os.path.join(OUTPUT_DIR, "images", split)
        os.makedirs(out_label, exist_ok=True)
        os.makedirs(out_img, exist_ok=True)

        for f in label_files[:]:  # copy để xóa dần
            label_path = os.path.join(label_dir, f)
            counts = parse_label_file(label_path)

            ok = False
            for cls, cnt in counts.items():
                if cls in target_counts[split] and current_counts[split][cls] + cnt <= target_counts[split][cls]:
                    ok = True
            if not ok:
                continue

            # copy label
            shutil.copy(label_path, out_label)

            # copy image
            name_wo_ext = os.path.splitext(f)[0]
            img_path = find_image(img_dir, name_wo_ext)
            if img_path:
                shutil.copy(img_path, out_img)

            # update counts
            for cls, cnt in counts.items():
                if cls in current_counts[split]:
                    current_counts[split][cls] += cnt

            # remove file đã dùng khỏi pool
            label_files.remove(f)

            # stop nếu đủ
            if all(current_counts[split][c] >= target_counts[split][c] for c in target_counts[split]):
                break

        print(f"[{split}] done. Object count:", current_counts[split])

if __name__ == "__main__":
    split_dataset()
