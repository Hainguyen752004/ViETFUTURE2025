# trong này là mấy cái tools đọc ảnh nhé
##  đầu tiên là Main.py
Script này giúp **thay đổi ID nhãn** trong các file nhãn định dạng YOLO (.txt).  
Ví dụ: đổi tất cả các đối tượng có `id = 0` thành `id = 4`.
---
###  Cấu hình

| Biến        | Ý nghĩa                                      | Ví dụ giá trị                                      |
|-------------|----------------------------------------------|----------------------------------------------------|
| `input_dir` | Thư mục chứa các file nhãn gốc (.txt)        | `D:/convert_data/dataPlate/labels/test`            |
| `output_dir`| Thư mục xuất file sau khi chuyển đổi         | `D:/convert_data/convert/labels/test`              |
| `original_id` | ID nhãn gốc cần thay đổi                   | `0`                                                |
| `new_id`    | ID nhãn mới sau khi thay đổi                 | `4`                                                |

---

###  Cách hoạt động

| Bước | Mô tả                                                                 |
|------|------------------------------------------------------------------------|
| 1    | Lấy tất cả file `.txt` trong `input_dir`.                             |
| 2    | Đọc từng dòng theo format YOLO: `class_id x_center y_center width height`. |
| 3    | Nếu `class_id == original_id` thì thay bằng `new_id`.                 |
| 4    | Ghi kết quả sang `output_dir` với cùng tên file.                      |

---

###  Ví dụ

| Trạng thái | Nội dung file                                                   |
|------------|-----------------------------------------------------------------|
| **Input** (`labels/test/0001.txt`)  | ```0 0.512 0.433 0.214 0.156```<br>```2 0.241 0.315 0.102 0.089``` |
| **Output** (`convert/labels/test/0001.txt`) | ```4 0.512 0.433 0.214 0.156```<br>```2 0.241 0.315 0.102 0.089``` |

---

###  Cách dùng

| Bước | Hướng dẫn                                                                 |
|------|----------------------------------------------------------------------------|
| 1    | Mở file Python và chỉnh sửa biến `input_dir`, `output_dir`, `original_id`, `new_id`. |
| 2    | Chạy script bằng lệnh: <br>```bash<br>python main.py<br>```     |
| 3    | File đã xử lý sẽ được lưu trong `output_dir`.                             |

---

### Kết quả

| Nội dung hiển thị trên màn hình |
|---------------------------------|
| ```Đã xử lý xong: D:/convert_data/dataPlate/labels/test → D:/convert_data/convert/labels/test``` |

## Totalimages

Script này giúp **đếm tổng số ảnh** trong một thư mục (bao gồm cả thư mục con), đồng thời thống kê theo từng định dạng ảnh.

---

### Cấu hình

| Biến          | Ý nghĩa                                   | Ví dụ giá trị                                               |
|---------------|-------------------------------------------|-------------------------------------------------------------|
| `folder_path` | Đường dẫn tới thư mục chứa ảnh cần đếm     | `Vehicles-coco.v2i.yolov11 (1)/train/images`                |
| `image_extensions` | Các định dạng ảnh được hỗ trợ        | `.jpg, .jpeg, .png, .bmp, .webp`                            |

---

###  Cách hoạt động

| Bước | Mô tả                                                                 |
|------|------------------------------------------------------------------------|
| 1    | Duyệt toàn bộ file trong `folder_path` và các thư mục con.            |
| 2    | Kiểm tra đuôi file có thuộc `image_extensions` hay không.             |
| 3    | Nếu hợp lệ → tăng `total` và cộng dồn vào thống kê từng loại ảnh.     |
| 4    | In ra **tổng số ảnh** và **số lượng theo từng định dạng**.            |

---

### Ví dụ

| Trạng thái | Nội dung hiển thị                                                |
|------------|------------------------------------------------------------------|
| **Output** | ```📸 Tổng số ảnh: 125``` <br>```  - .jpg: 100 ảnh``` <br>```  - .png: 25 ảnh``` |

---

### Cách dùng

| Bước | Hướng dẫn                                                                 |
|------|----------------------------------------------------------------------------|
| 1    | Mở file Python và chỉnh sửa `folder_path` để trỏ đến thư mục chứa ảnh.   |
| 2    | Chạy script bằng lệnh: <br>```bash<br>python count_images.py<br>```      |
| 3    | Xem kết quả thống kê trên màn hình.                                      |

---

### Kết quả

| Ý nghĩa kết quả |
|-----------------|
| Hiển thị **tổng số ảnh** tìm thấy trong thư mục (bao gồm thư mục con). |
| Hiển thị chi tiết số lượng ảnh theo từng định dạng (`.jpg`, `.png`, ...). |

## Countclass

Script này giúp **thống kê số lượng object** và **số lượng ảnh chứa mỗi class** từ các file nhãn YOLO (.txt).

---

### Cấu hình

| Biến            | Ý nghĩa                                          | Ví dụ giá trị              |
|-----------------|--------------------------------------------------|----------------------------|
| `label_folder`  | Đường dẫn tới thư mục chứa file nhãn `.txt`      | `5class/train/labels`      |

---

### Cách hoạt động

| Bước | Mô tả                                                                 |
|------|------------------------------------------------------------------------|
| 1    | Duyệt tất cả file `.txt` trong thư mục `label_folder`.                |
| 2    | Đọc từng dòng (theo format YOLO: `class_id x_center y_center width height`). |
| 3    | Đếm tổng số **object** cho mỗi `class_id`.                           |
| 4    | Ghi nhận số **ảnh chứa class** (mỗi ảnh tính 1 lần cho mỗi class).   |
| 5    | In ra kết quả thống kê.                                               |

---

### Ví dụ

| Trạng thái | Nội dung hiển thị                                                |
|------------|------------------------------------------------------------------|
| **Output** | ```Tổng số ảnh có nhãn: 250``` <br><br>```Số lượng object theo class:``` <br>```Class 0: 530 objects``` <br>```Class 1: 412 objects``` <br><br>```Số lượng ảnh chứa mỗi class:``` <br>```Class 0: 210 images``` <br>```Class 1: 178 images``` |

---

### Cách dùng

| Bước | Hướng dẫn                                                                 |
|------|----------------------------------------------------------------------------|
| 1    | Mở file Python và chỉnh sửa `label_folder` để trỏ đến thư mục nhãn.       |
| 2    | Chạy script bằng lệnh: <br>```bash<br>python count_labels.py<br>```       |
| 3    | Xem kết quả thống kê trên màn hình.                                       |

---

###Kết quả

| Ý nghĩa kết quả |
|-----------------|
| **Tổng số ảnh có nhãn** → số file `.txt` hợp lệ có chứa object. |
| **Số lượng object theo class** → tổng số đối tượng thuộc mỗi class. |
| **Số lượng ảnh chứa mỗi class** → số ảnh trong đó class xuất hiện ít nhất một lần. |

