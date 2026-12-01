# Kiểm tra tái lập

- **Ngày kiểm tra:** 01/12/2026.
- **Máy:** Máy của Tùng Hiếu.
- **OS:** Windows build 26300.
- **Môi trường:** coffee_check, Python 3.11.18.
- **Commit đã kiểm tra:** main `d42b91b0c6c1bce16f4bdc2e341f644dea670fca`.

Đầu tiên clone repo vào thư mục mới, sau đó tạo môi trường từ environment.yml và chuẩn bị dữ liệu theo README: ba CSV Kaggle trong data/raw/ và FAOSTAT_coffee.csv trong data/external/. Các CSV CQI đã đối chiếu MD5 với README và bản tải mới; FAOSTAT sử dụng bản đã tải trước đó theo bộ lọc README, chưa kiểm tra tải mới.

Tiếp theo chạy toàn bộ tám notebook theo thứ tự README bằng `jupyter nbconvert --to notebook --execute`, sử dụng kernel mới cho từng notebook. Ghi nhận OK/FAIL, lỗi và đối chiếu các số liệu chính với output đã lưu. Cả tám notebook đều trả mã 0; không sửa code hoặc bỏ cell để chạy qua.

| Notebook | Kết quả | Lỗi | Người sửa |
|---|---|---|---|
| 01_collection_exploration.ipynb | OK | — | — |
| 02_analysis_q1.ipynb | OK | — | — |
| 02_analysis_q3.ipynb | OK | — | — |
| 02_analysis_q4.ipynb | OK | — | — |
| 02_analysis_q5.ipynb | OK | — | — |
| 02_analysis_q6.ipynb | OK | — | — |
| 03_ml_question.ipynb | OK | Cảnh báo joblib resource_tracker KeyError khi dọn file tạm trên Windows; không làm lỗi cell hoặc thay đổi kết quả, nbconvert trả mã 0. | Không cần sửa (cảnh báo joblib trên Windows) |
| 04_summary.ipynb | OK | — | — |

| Số liệu | Notebook | Kết quả chạy lại | Khớp output đã lưu |
|---|---|---|---|
| Q1 natural − washed | 02_q1 | +0,25 [0,07; 0,50] | Có |
| Q3 đạt chuẩn − còn lại | 02_q3 | +0,345 [0,160; 0,585] | Có |
| Q4 độ dốc sau kiểm soát | 02_q4 | +0,033 [−0,010; 0,091] | Có |
| Q5 Spearman | 02_q5 | 0,227 [−0,227; 0,586] | Có |
| Q6 spread Aftertaste | 02_q6 | 0,885 | Có |
| Q2 MAE test Ridge | 03 | 1,324 | Có |
