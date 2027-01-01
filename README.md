# DS102 — HỌC MÁY THỐNG KÊ (THỰC HÀNH)

Repository lưu trữ các bài tập thực hành môn **DS102 – Học máy thống kê** (Trường ĐH Công nghệ Thông tin - ĐHQG-HCM).

---

## Danh Sách Bài Tập

### Tuần 1: Bài Tập Tuần 1 (`BaiTapTuan1/`)
* **Bài 1 (`BaiTapTuan1/Bài 1/`)**:
  * Thuật toán tối ưu hóa **Newton-Raphson** đa biến (`newton-raphson.py`).
  * Tìm điểm cực tiểu toàn cục của hàm mục tiêu dựa trên Gradient và ma trận Hessian.
* **Bài 2 (`BaiTapTuan1/Bài 2/`)**:
  * Thu thập dữ liệu web từ **Books to Scrape** (`https://books.toscrape.com`).
  * Bóc tách 50 trang danh mục (1.000 cuốn sách) bằng `requests` và `BeautifulSoup4`.
  * Lưu trữ dữ liệu sạch dưới đầy đủ các định dạng: **TSV, CSV, JSON** và cơ sở dữ liệu **SQLite** (`data/`).
  * Báo cáo và phân tích dữ liệu thực nghiệm trong Notebook (`notebooks/01_thuc_nghiem_books.ipynb`).

### Tuần 2: Logistic Regression & Softmax Regression (`BaiTapTuan2/`)
* **Lý thuyết (`preliminaries.ipynb`)**:
  * Suy diễn xác suất hậu nghiệm Bayes, hàm Sigmoid & Softmax từ mô hình Gaussian Likelihood.
  * Đạo hàm tường minh của hàm mất mát Cross-Entropy theo trọng số $W$.
* **Module Python (`data.py`, `models.py`, `main.py`) & Bài tập chính (`assignments.ipynb`)**:
  * **Assignment 1 (4đ)**: Xây dựng Logistic Regression bằng NumPy thuần, huấn luyện bằng Gradient Descent phân loại chữ số 0 và 1 trên MNIST, trực quan hóa đồ thị loss.
  * **Assignment 2 (4đ)**: Xây dựng Softmax Regression bằng NumPy thuần phân loại 10 chữ số (0–9) trên MNIST, trực quan hóa đồ thị loss.
  * **Assignment 3 (2đ)**: Triển khai và đối chiếu bằng thư viện Scikit-Learn.
* **Bài tập mở rộng Bonus (+1 điểm) (`bonus_crawled_data.ipynb`)**:
  * Áp dụng `LogisticRegression` và `SoftmaxRegression` tự cài đặt lên bộ dữ liệu **Open Food Facts** (1.004 sản phẩm dinh dưỡng) thu thập từ Tuần 1.
  * **Binary Classification**: Phân loại thực phẩm lành mạnh (`is_healthy`: Grade A/B vs Grade C/D/E) và phân tích ý nghĩa thống kê của các trọng số dinh dưỡng (đường, muối, chất béo bão hòa, đạm).
  * **Multi-class Classification**: Phân loại chuẩn quốc tế **Nutri-Score** (5 lớp: A, B, C, D, E).

### Tuần 3: Linear Regression & OLS (`BaiTapTuan3/`)
* **Lý thuyết (`preliminaries.ipynb`)**:
  * Định nghĩa bài toán hồi quy xấp xỉ hàm, hàm lỗi tổng bình phương (Sum-of-Square Error / MSE).
  * Ước lượng OLS (Ordinary Least Squares) $\hat{\beta} = (X^T X)^{-1} X^T y$.
  * Định lý Gauss-Markov: OLS là ước lượng tuyến tính không chệch tốt nhất (BLUE - Best Linear Unbiased Estimator).
  * Góc nhìn Maximum Likelihood (ML) với giả định nhiễu Gaussian và Maximum A Posteriori (MAP) với tiên nghiệm Gaussian dẫn đến chuẩn hóa $L_2$ (Ridge / Weight Decay).
* **Module Python (`model.py`, `main.py`) & Bài tập thực hành (`assignments.ipynb`)**:
  * **Assignment 1 (3đ)**: Xây dựng lớp `LinearRegressionNumPy` thuần NumPy giải Normal Equation qua nghiệm đóng $\hat{\beta} = (X^T X)^{-1} X^T y$. Huấn luyện và đánh giá trên bộ dữ liệu thực tế **Forest Fires** (517 mẫu), vẽ biểu đồ Scatter Plot $y_{test}$ vs $\hat{y}$.
  * **Assignment 2 (3đ)**: Chuẩn hóa dữ liệu Z-score ($Mean=0, Var=1$), phân tích tính bất biến hình học của nghiệm đóng OLS và sự cải thiện của chỉ số điều kiện $\kappa(X)$ (tính trên toàn bộ 517 mẫu: từ $\approx 20,600$ xuống $\approx 22$).
  * **Assignment 3 (2đ)**: Khử đa cộng tuyến (Collinearity) qua phân tích ma trận tương quan Pearson và bẫy biến giả (Dummy Variable Trap). Loại bỏ `DC` (tương quan cao với `DMC`) giúp ma trận $X^T X$ ổn định và hạn chế nguy cơ thổi phồng phương sai (Variance Inflation).
  * **Assignment 4 (2đ)**: Cài đặt và đối chiếu với `sklearn.linear_model.LinearRegression`. Độ lệch giữa nghiệm tự viết bằng NumPy và Scikit-Learn đạt mức $< 10^{-8}$, chứng minh tính chính xác tuyệt đối.

### Tuần 4: Support Vector Machine (SVM) (`BaiTapTuan4/`)
* **Lý thuyết (`lagrange-KTT-multiplier.ipynb`, `preliminaries.ipynb`, `SMO.ipynb`)**:
  * Cơ sở toán học nhân tử Lagrange và điều kiện KKT (Karush-Kuhn-Tucker) trong bài toán tối ưu có ràng buộc đẳng thức và bất đẳng thức.
  * Biểu diễn đối ngẫu (Dual representation), Định lý Mercer và Hinge Loss cho Soft-margin SVM.
* **Module Python (`dataset.py`, `svm.py`, `main.py`) & Bài tập thực hành (`assignments.ipynb`)**:
  * **Assignment 3**: Cài đặt mô hình Soft-margin SVM bằng NumPy thuần, tối ưu Hinge Loss qua thuật toán Stochastic Gradient Descent (mini-batch SGD) trên bộ dữ liệu ảnh **Chest X-Ray Images (Pneumonia)** resize $512 \times 512$ (Precision: `0.7083`, Recall: `0.9897`, F1-Score: `0.8257`).
  * **Assignment 4**: Triển khai mô hình SVM bằng `sklearn.svm.LinearSVC` trên cùng bộ dữ liệu Chest X-Ray $512 \times 512$ (Precision: `0.7183`, Recall: `0.9872`, F1-Score: `0.8315`) và đối chiếu kết quả giữa hai mô hình.

### Tuần 5: K-means Clustering (`BaiTapTuan5/`)
* **Lý thuyết (`preliminaries.ipynb`)**:
  * K-means Clustering và cách tối ưu bằng thuật toán EM (Expectation-Maximization).
  * Gaussian Mixture Model (GMM) và các công thức E-step, M-step.
* **Module Python (`Kmean.py`) & Bài tập thực hành (đề bài: `assignments.ipynb`)**:
  * `Kmean.py`: lớp `Kmeans` cài đặt bằng NumPy (tính khoảng cách bằng `scipy.spatial.distance.cdist`).
  * **Assignment 1 (2đ)**: 3 cụm Gaussian, mỗi cụm 200 điểm, $\Sigma = I$ (`Assignment1.py`).
  * **Assignment 2 (2đ)**: 3 cụm chênh lệch kích thước 200 / 200 / 1000 điểm (`Assignment2.py`).
  * **Assignment 3 (2đ)**: cụm tại $(3, 6)$ có hiệp phương sai $\Sigma_2 = \mathrm{diag}(10, 1)$ (`Assignment3.py`).

### Tuần 6: Principal Component Analysis (PCA) (`BaiTapTuan6/`)
* **Lý thuyết (`preliminaries.ipynb`)**:
  * PCA theo hướng cực đại phương sai và cực tiểu sai số tái tạo.
  * Probabilistic PCA (PPCA).
* **Module Python (`data.py`, `pca.py`, `main.py`) & Bài tập thực hành (`PCA.ipynb`, đề bài: `assignment.ipynb`)**:
  * Dữ liệu: bộ ảnh khuôn mặt **Yale** (15 người, 165 ảnh $116 \times 98$, lưu ở `yalefaces/`). Bỏ 9 ảnh trùng trong bộ gốc còn 156 ảnh, mỗi người lấy ngẫu nhiên 3 ảnh làm test (111 train / 45 test).
  * **Assignment 1 (4đ)**: Cài đặt PCA bằng NumPy (`pca.py`), giải trị riêng trên ma trận $N \times N$ thay cho ma trận hiệp phương sai $D \times D$.
  * **Assignment 2 (4đ)**: Xấp xỉ không gian chính 20 chiều (giữ khoảng 84% phương sai) và vẽ 20 vector cơ sở (eigenfaces).
  * **Assignment 3 (2đ)**: Nhận diện người bằng ảnh train gần nhất trong không gian PCA. Accuracy `0.7333` (33/45), trung bình 20 lần chia ngẫu nhiên là `0.7711`.


---

## Hướng Dẫn Cài Đặt & Chạy

1. **Cài đặt môi trường & thư viện**:
   ```bash
   pip install requests beautifulsoup4 pandas numpy scipy scikit-learn matplotlib
   ```

2. **Chạy Bài Tập Tuần 1**:
   ```bash
   python "BaiTapTuan1/Bài 1/newton-raphson.py"
   python "BaiTapTuan1/Bài 2/main.py"
   ```

3. **Chạy Bài Tập Tuần 2**:
   * Chạy qua terminal: `python BaiTapTuan2/main.py`
   * Hoặc mở Notebook: `BaiTapTuan2/assignments.ipynb` (MNIST - 10 điểm) và `BaiTapTuan2/bonus_crawled_data.ipynb` (Bonus +1 điểm).

4. **Chạy Bài Tập Tuần 3**:
   * Chạy qua terminal: `python BaiTapTuan3/main.py`
   * Hoặc mở Notebook: `BaiTapTuan3/assignments.ipynb` (Linear Regression & OLS - 10 điểm).

5. **Chạy Bài Tập Tuần 4**:
   * Chạy qua terminal: `python BaiTapTuan4/main.py`
   * Hoặc mở Notebook: `BaiTapTuan4/assignments.ipynb` (Soft-margin SVM với SGD & Scikit-Learn trên Chest X-Ray 512x512).

6. **Chạy Bài Tập Tuần 5**:
   ```bash
   python BaiTapTuan5/Assignment1.py
   python BaiTapTuan5/Assignment2.py
   python BaiTapTuan5/Assignment3.py
   ```

7. **Chạy Bài Tập Tuần 6**:
   * Chạy qua terminal: `python BaiTapTuan6/main.py`
   * Hoặc mở Notebook: `BaiTapTuan6/PCA.ipynb`.


