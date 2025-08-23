import os

# === CẤU HÌNH NHẬP XUẤT ===
input_dir = r'D:/convert_data/dataPlate/labels/test'         # 🔁 Đường dẫn gốc chứa các file txt cần xử lý
output_dir = r'D:/convert_data/convert/labels/test'  # 🆕 Thư mục bạn muốn xuất ra

original_id = '0'
new_id = '4'

os.makedirs(output_dir, exist_ok=True)

# === CHUYỂN ĐỔI FILE ===
for file in os.listdir(input_dir):
    if not file.endswith('.txt'):
        continue

    input_path = os.path.join(input_dir, file)
    output_path = os.path.join(output_dir, file)

    with open(input_path, 'r') as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        parts = line.strip().split()
        if parts[0] == original_id:
            parts[0] = new_id
        new_lines.append(' '.join(parts) + '\n')

    with open(output_path, 'w') as f:
        f.writelines(new_lines)

print(f"✅ Đã xử lý xong: {input_dir} → {output_dir}")
