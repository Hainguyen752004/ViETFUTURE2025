import os
import shutil

# ==== cấu hình ====
class_id_to_keep = 0   # ID class muốn lọc (vd 1 = Car)
labels_dir = "Vehicles-coco.v2i.yolov11 (1)/train/labels"
images_dir = "Vehicles-coco.v2i.yolov11 (1)/train/images"

# Thư mục output (giữ cấu trúc YOLO)
output_images_dir = f"filtered/images/train"
output_labels_dir = f"filtered/labels/train"

os.makedirs(output_labels_dir, exist_ok=True)
os.makedirs(output_images_dir, exist_ok=True)

count = 0
for label_file in os.listdir(labels_dir):
    if not label_file.endswith(".txt"):
        continue
    
    label_path = os.path.join(labels_dir, label_file)
    with open(label_path, "r") as f:
        lines = f.readlines()
    
    # check xem có object class_id_to_keep không
    has_class = any(line.strip().startswith(str(class_id_to_keep) + " ") for line in lines)
    
    if has_class:
        # copy file label
        shutil.copy(label_path, os.path.join(output_labels_dir, label_file))
        
        # copy file ảnh tương ứng
        image_file = os.path.splitext(label_file)[0] + ".jpg"
        image_path = os.path.join(images_dir, image_file)
        if os.path.exists(image_path):
            shutil.copy(image_path, os.path.join(output_images_dir, image_file))
        
        count += 1

print(f"✅ Đã lọc xong {count} ảnh chứa class {class_id_to_keep}")
print(f"Ảnh lưu tại: {output_images_dir}")
print(f"Nhãn lưu tại: {output_labels_dir}")
