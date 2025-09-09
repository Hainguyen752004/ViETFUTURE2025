import os
import shutil
import random

# Đường dẫn
train_img_dir = "filtered/images/train"
train_lbl_dir = "filtered/labels/train"

valid_img_dir = "filtered/images/valid"
valid_lbl_dir = "filtered/labels/valid"

test_img_dir = "filtered/images/test"
test_lbl_dir = "filtered/labels/test"

# Tạo thư mục valid/test nếu chưa có
os.makedirs(valid_img_dir, exist_ok=True)
os.makedirs(valid_lbl_dir, exist_ok=True)
os.makedirs(test_img_dir, exist_ok=True)
os.makedirs(test_lbl_dir, exist_ok=True)

# Lấy danh sách file txt trong train
label_files = [f for f in os.listdir(train_lbl_dir) if f.endswith(".txt")]

# Shuffle để chọn ngẫu nhiên
random.shuffle(label_files)

# Ví dụ: chuyển 2000 ảnh sang valid, 1000 ảnh sang test
move_to_valid = label_files[:2000]
move_to_test  = label_files[2000:3000]

def move_files(file_list, target_img_dir, target_lbl_dir):
    for lbl_file in file_list:
        img_file = lbl_file.replace(".txt", ".jpg")  
        src_img = os.path.join(train_img_dir, img_file)
        src_lbl = os.path.join(train_lbl_dir, lbl_file)
        dst_img = os.path.join(target_img_dir, img_file)
        dst_lbl = os.path.join(target_lbl_dir, lbl_file)

        if os.path.exists(src_img) and os.path.exists(src_lbl):
            shutil.move(src_img, dst_img)
            shutil.move(src_lbl, dst_lbl)

# Chuyển ảnh
move_files(move_to_valid, valid_img_dir, valid_lbl_dir)
move_files(move_to_test, test_img_dir, test_lbl_dir)

print("Đã di chuyển xong!")
