import os
import shutil

# Thư mục chứa các file label YOLO .txt
input_dir = r"./plate/labels/train"     # đổi thành thư mục của anh
output_dir = r"./plate/label/train"

# Tạo thư mục output nếu chưa có
os.makedirs(output_dir, exist_ok=True)

for file in os.listdir(input_dir):
    if file.endswith(".txt"):
        file_path = os.path.join(input_dir, file)

        # Đọc dòng đầu tiên trong file (class đầu tiên YOLO)
        with open(file_path, "r", encoding="utf-8") as f:
            first_line = f.readline().strip()

        if first_line:
            # class_id là số đầu tiên (trước khoảng trắng)
            class_id = first_line.split()[0]

            # Tạo thư mục theo class_id
            class_folder = os.path.join(output_dir, f"label{class_id}")
            os.makedirs(class_folder, exist_ok=True)

            # Copy hoặc Move file vào thư mục
            shutil.copy(file_path, os.path.join(class_folder, file))
            # 👉 Nếu muốn MOVE thì dùng: shutil.move(file_path, os.path.join(class_folder, file))

print("✅ Hoàn tất phân loại file label YOLO.")