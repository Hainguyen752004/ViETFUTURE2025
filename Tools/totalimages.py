import os

def count_images(folder_path):
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
    total = 0
    per_extension = {}

    for root, _, files in os.walk(folder_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in image_extensions:
                total += 1
                per_extension[ext] = per_extension.get(ext, 0) + 1

    print(f"📸 Tổng số ảnh: {total}")
    for ext, count in per_extension.items():
        print(f"  - {ext}: {count} ảnh")

# Đổi path tại đây cho phù hợp
if __name__ == "__main__":
    folder_path = "Vehicles-coco.v2i.yolov11 (1)/train/images"
    count_images(folder_path)
