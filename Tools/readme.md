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

