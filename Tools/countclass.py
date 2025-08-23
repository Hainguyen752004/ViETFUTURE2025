import os
from collections import defaultdict

# Đường dẫn tới thư mục label
label_folder = '5class/train/labels' 

# Đếm số lượng object và số ảnh chứa mỗi class
object_count = defaultdict(int)
image_with_class_count = defaultdict(int)

total_images = 0

for label_file in os.listdir(label_folder):
    if not label_file.endswith('.txt'):
        continue

    filepath = os.path.join(label_folder, label_file)
    with open(filepath, 'r') as f:
        lines = f.readlines()

    if not lines:
        continue

    total_images += 1
    classes_in_image = set()

    for line in lines:
        parts = line.strip().split()
        if len(parts) < 1:
            continue
        class_id = int(parts[0])
        object_count[class_id] += 1
        classes_in_image.add(class_id)

    for class_id in classes_in_image:
        image_with_class_count[class_id] += 1

# In kết quả
print(f"Tổng số ảnh có nhãn: {total_images}")
print("\nSố lượng object theo class:")
for class_id in sorted(object_count.keys()):
    print(f"Class {class_id}: {object_count[class_id]} objects")

print("\nSố lượng ảnh chứa mỗi class:")
for class_id in sorted(image_with_class_count.keys()):
    print(f"Class {class_id}: {image_with_class_count[class_id]} images")
