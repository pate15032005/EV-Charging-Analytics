# Nhật ký Sử dụng Công cụ AI (LLM Usage Log)

File này ghi nhận minh bạch việc sử dụng các công cụ AI/LLM trong quá trình thực hiện đồ án **CSC17104 – Programming for Data Science** theo quy định liêm chính học thuật của môn học. Nhóm chỉ sử dụng LLM như một **trợ lý kỹ thuật và gia sư** (tra cứu cú pháp, giải thích khái niệm thống kê, rà soát lỗi logic/định dạng và gỡ lỗi thư viện); toàn bộ giả thuyết nghiên cứu, lập trình, kiểm chứng số liệu và kết luận đều do thành viên trực tiếp thực hiện và chịu trách nhiệm.

---

## Phần 1: Nhật ký của Nguyễn Nhật Tân (MSSV: 24120437)

*Phạm vi phụ trách: `notebooks/03_exploring_data.ipynb` (EDA), `notebooks/04_question5.ipynb` (Câu hỏi 5), `notebooks/4.1_regression.ipynb` & `src/features.py` (Câu hỏi 6 – Machine Learning), và khung trình bày LaTeX Beamer.*

### 1.1. Khám phá dữ liệu (`notebooks/03_exploring_data.ipynb`)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
| Gemini| Hỏi cách chọn thước đo thống kê và biểu đồ phù hợp cho dữ liệu phân phối lệch phải mạnh (như `Energy (kWh)`, `idle_time_hours`, `Fee`), cũng như cách xử lý hiển thị histogram khi có các giá trị ngoại lai cực lớn. | Dùng gợi ý để chuyển trọng tâm mô tả sang **Median/IQR** thay vì chỉ dùng Mean/Std; tự thiết lập ngưỡng hiển thị phân vị 99% cho histogram và tách riêng phần kiểm tra ngoại lai ở mục 4.3, đối chiếu lại toàn bộ số liệu trực tiếp trên tập `259.411` phiên. |
| Gemini | Tra cứu cú pháp `matplotlib`/`seaborn` để vẽ biểu đồ cột/heatmap theo thứ trong tuần × giờ bắt đầu và rà soát cách diễn giải mối quan hệ giữa biến thời lượng với `Energy (kWh)`. | Tự viết code tổng hợp dữ liệu và kiểm tra lại các hệ số tương quan ($r = 0,87$ với thời gian thực sạc vs $r = 0,64$ với tổng thời lượng cắm); tự chỉnh lại nhận xét để tách bạch rõ hiện tượng thiếu dữ liệu thiết bị trước năm 2017 (`30,43%`). |

### 1.2. Câu hỏi 5 — Chính sách thu phí và `idle_time_mins` (`notebooks/04_question5.ipynb`)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
|Antigravity | Hỏi giải thích bản chất toán học của kiểm định **Mann–Whitney U** (cách chuyển đổi $U$ sang $z$-score và *p-value* khi cỡ mẫu lớn), ý nghĩa kích thước hiệu ứng (*Cohen's d*, *Rank-biserial r*) và khoảng tin cậy Bootstrap 95%. | Hiểu rõ vì sao *p-value* nhỏ hơn $10^{-100}$ khi $N > 247.000$ và không đồng nghĩa với độ lớn tác động; tự viết hàm `run_inference` và bổ sung thêm kích thước hiệu ứng để đánh giá thực chất mức giảm. |
| Gemini & Antigravity | Nhờ phản biện tính hợp lý của thiết kế Pre–Post, biểu đồ chuỗi thời gian và các kịch bản kiểm tra độ vững. | Tiếp thu 3 góp ý kỹ thuật quan trọng và tự sửa lại code: (1) tách đường trượt `rolling(3)` riêng Trước và Sau `08/2017` thay vì dùng `center=True` vắt ngang mốc thu phí; (2) đổi bảng màu Heatmap sang phân kỳ `RdBu_r` (`center=0`) để tách biệt ô tăng `+2,7` phút; (3) sửa lỗi điều kiện lọc ngày kết thúc Kịch bản 3 (`< "2019-02-01"`) và thêm kiểm chứng tỷ lệ `Fee > 0`. |
| Antigravity | Nhờ rà soát tính nhất quán về cấp đề mục, định dạng số tiếng Việt và văn phong nhận định theo kế hoạch trình bày chung của nhóm. | Tự đối chiếu lại từng con số trong Markdown với output sau khi chạy lại toàn bộ notebook; chỉnh sửa các câu khẳng định nhân quả quá mức để nhất quán với hạn chế thiếu nhóm trạm đối chứng. |

### 1.3. Câu hỏi 6 (ML) — Dự báo điện năng tiêu thụ (`notebooks/4.1_regression.ipynb` & `src/features.py`)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
| Gemini & ChatGPT | Hỏi cách thiết kế đặc trưng lịch sử nhân quả (không rò rỉ dữ liệu tương lai tại thời điểm $t_i^{\text{start}}$) bằng `np.searchsorted` và cách đóng gói `ColumnTransformer` + `TimeSeriesSplit` trong `scikit-learn Pipeline`. | Tự xây dựng module `src/features.py` với cơ chế Waterfall Prior 3 tầng (`User EMA → Station EMA → Global Mean`) và tự viết unit test `test_no_temporal_leakage`. |
| Gemini & Antigravity | Nhờ rà soát lỗi rò rỉ biên tiềm ẩn trong `src/features.py` và gỡ lỗi tương thích thư viện khi chạy trên nhiều môi trường Python (`WSL` và `Anaconda Windows`). | Phát hiện trường hợp `End Date UTC == Start Date UTC` trên 12 phiên lỗi mốc giờ nên đã tự bổ sung hàm `_effective_end_ns` và nâng cấp unit test gây nhiễu cả các phiên đang sạc dở; sửa `root_mean_squared_error` thành `np.sqrt(mean_squared_error(...))` và tách `set_xticks` + `set_xticklabels` cho `boxplot` để chạy được trên mọi phiên bản `sklearn`/`matplotlib`. |
| Antigravity | Hỏi cách cải thiện trực quan hóa (vị trí Legend trên Hình Q6.1B, căn nhãn trên Hình Q6.2) và làm rõ cách diễn giải `Station-Day WAPE`. | Tự chạy lại toàn bộ `4.1_regression.ipynb` từ đầu đến cuối, cập nhật lại các chỉ số mới (`Test 1 MAE = 3,577`, `WAPE = 20,56%`) vào phần kết luận và diễn giải chính xác chỉ số WAPE cộng gộp các phiên thực tế đến sạc trong ngày. |

### 1.4. Quy trình Git & Khung trình bày Slide (LaTeX Beamer)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
| Antigravity | Hỏi xử lý cảnh báo `LF/CRLF`, xung đột file tạm khi merge Git, thoát trình soạn thảo Vim khi `git merge` và gợi ý khung LaTeX Beamer theo yêu cầu đồ án. | Tự thực hiện các thao tác Git theo nhánh thành viên (`Tan → main`); tự tùy biến màu sắc, bố cục file tách rời (`main.tex` + `Tan.tex`), tự xuất ảnh từ notebook và kiểm tra đối chiếu số liệu trên từng slide. |

---
