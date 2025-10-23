# Hướng dẫn sử dụng chương trình phân cụm dữ liệu laptop

## 1. Giới thiệu
Chương trình này thực hiện quá trình thu thập, xử lý, và phân tích dữ liệu laptop, bao gồm các bước crawl dữ liệu, làm sạch, tạo đặc trưng, chia tập và phân cụm bằng K-Means và GMM.

## 2. Trình tự thực hiện
Làm theo các bước sau để chạy toàn bộ pipeline:

### Bước 1: Crawl URL
- Mở và chạy notebook `1-crawl/crawl_url.py` để thu thập danh sách URL sản phẩm laptop.

### Bước 2: Crawl dữ liệu laptop
- Mở và chạy notebook `1-crawl/crawl_data.py` để lấy thông tin chi tiết từng laptop từ các URL đã thu thập.

### Bước 3: Crawl bảng xếp hạng CPU
- Mở và chạy notebook `1-crawl/crawl_CPU_rank.ipynb` để lấy dữ liệu xếp hạng hiệu năng CPU.

### Bước 4: Crawl bảng xếp hạng GPU
- Mở và chạy notebook `1-crawl/crawl_GPU_rank.ipynb` để lấy dữ liệu xếp hạng hiệu năng GPU.

### Bước 5: Làm sạch dữ liệu
- Mở và chạy notebook `2-clean/clean.ipynb` để làm sạch, chuẩn hóa và xử lý dữ liệu thô.

### Bước 6: Tạo đặc trưng (Feature Engineering)
- Mở và chạy notebook `3-feature/feature_engineering.ipynb` để tạo các đặc trưng mới, mã hóa và chuẩn hóa dữ liệu.

### Bước 7: Chia tập dữ liệu
- Mở và chạy notebook `4-split_data/remove_duplicate.ipynb` để loại bỏ trùng lặp và chia dữ liệu thành tập train/test.

### Bước 8: Phân cụm bằng GMM
- Mở và chạy notebook `5-clustering/GMM.ipynb` để thực hiện phân cụm Gaussian Mixture Model, đánh giá và trực quan hóa kết quả.

### Bước 9: Phân cụm bằng K-Means
- Mở và chạy notebook `5-clustering/k-means.ipynb` để thực hiện phân cụm K-Means, đánh giá và trực quan hóa kết quả.

### Bước 10: Mô hình phân loại logictics regression và random forest 
- Mở và chạy notebook `66-classfiering/Phanloaiphankhuc.ipynb` để thực hiện phân loại, đánh giá và trực quan hóa kết quả.


## 3. Lưu ý
- Các file dữ liệu trung gian sẽ được lưu trong thư mục `0-data/`.
- Nên chạy các notebook theo đúng thứ tự để đảm bảo dữ liệu đầu vào hợp lệ cho các bước tiếp theo.
- Có thể tham khảo thêm các notebook `bieudo.ipynb` và `soánh.ipynb` để xem trực quan hóa, so sánh và giải thích chi tiết về pipeline.

## 4. Yêu cầu môi trường
- Python 3.x
- Các thư viện: pandas, numpy, scikit-learn, matplotlib, seaborn, jupyter notebook

Cài đặt thư viện (nếu cần):
```
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
```
