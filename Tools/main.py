import os
import shutil

# === CẤU HÌNH NHẬP XUẤT ===
input_labels = r"train\labels"
input_images = r"train\images"

output_labels = r"yel\labels\train"
output_images = r"yel\images\train"

original_id = "0"
new_id = "7"

os.makedirs(output_labels, exist_ok=True)
os.makedirs(output_images, exist_ok=True)

# === CHUYỂN ĐỔI FILE ===
for file in os.listdir(input_labels):
    if not file.endswith(".txt"):
        continue

    input_label_path = os.path.join(input_labels, file)
    output_label_path = os.path.join(output_labels, file)

    with open(input_label_path, "r") as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        parts = line.strip().split()
        if parts[0] == original_id:   # ✅ chỉ giữ class cần
            parts[0] = new_id
            new_lines.append(" ".join(parts) + "\n")

    # ❌ Nếu không có class nào cần thì bỏ qua
    if new_lines:
        # Ghi file label mới
        with open(output_label_path, "w") as f:
            f.writelines(new_lines)

        # Copy ảnh tương ứng
        image_name = os.path.splitext(file)[0]
        for ext in [".jpg", ".png", ".jpeg"]:
            input_image_path = os.path.join(input_images, image_name + ext)
            if os.path.exists(input_image_path):
                shutil.copy(input_image_path, output_images)
                break

print(f"✅ Đã xử lý xong: {input_labels} → {output_labels}")
