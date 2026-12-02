# Nhật ký Sử dụng Công cụ AI (LLM Usage Log)

File này ghi nhận minh bạch việc sử dụng các công cụ AI/LLM trong quá trình thực hiện đồ án **CSC17104 – Programming for Data Science** theo quy định liêm chính học thuật của môn học. Nhóm chỉ sử dụng LLM như một **trợ lý kỹ thuật và gia sư** (tra cứu cú pháp, giải thích khái niệm thống kê, rà soát lỗi logic/định dạng và gỡ lỗi thư viện); toàn bộ giả thuyết nghiên cứu, lập trình, kiểm chứng số liệu và kết luận đều do thành viên trực tiếp thực hiện và chịu trách nhiệm.

---

## Phần 1: Nhật ký của Nguyễn Nhật Tân (MSSV: 24120437)

*Phạm vi phụ trách: `notebooks/03_exploring_data.ipynb` (EDA), `notebooks/04_question5.ipynb` (Câu hỏi 5), `notebooks/4.1_regression.ipynb` & `src/features.py` (Câu hỏi 6 – Machine Learning), và khung trình bày LaTeX Beamer.*

### 1.1. Khám phá dữ liệu (`notebooks/03_exploring_data.ipynb`)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
| Gemini / ChatGPT | Hỏi cách chọn thước đo thống kê và biểu đồ phù hợp cho dữ liệu phân phối lệch phải mạnh (như `Energy (kWh)`, `idle_time_hours`, `Fee`), cũng như cách xử lý hiển thị histogram khi có các giá trị ngoại lai cực lớn. | Dùng gợi ý để chuyển trọng tâm mô tả sang **Median/IQR** thay vì chỉ dùng Mean/Std; tự thiết lập ngưỡng hiển thị phân vị 99% cho histogram và tách riêng phần kiểm tra ngoại lai ở mục 4.3, đối chiếu lại toàn bộ số liệu trực tiếp trên tập `259.411` phiên. |
| Gemini / ChatGPT | Tra cứu cú pháp `matplotlib`/`seaborn` để vẽ biểu đồ cột/heatmap theo thứ trong tuần × giờ bắt đầu và rà soát cách diễn giải mối quan hệ giữa biến thời lượng với `Energy (kWh)`. | Tự viết code tổng hợp dữ liệu và kiểm tra lại các hệ số tương quan ($r = 0,87$ với thời gian thực sạc vs $r = 0,64$ với tổng thời lượng cắm); tự chỉnh lại nhận xét để tách bạch rõ hiện tượng thiếu dữ liệu thiết bị trước năm 2017 (`30,43%`). |

### 1.2. Câu hỏi 5 — Chính sách thu phí và `idle_time_mins` (`notebooks/04_question5.ipynb`)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
| Gemini / Antigravity | Hỏi giải thích bản chất toán học của kiểm định **Mann–Whitney U** (cách chuyển đổi $U$ sang $z$-score và *p-value* khi cỡ mẫu lớn), ý nghĩa kích thước hiệu ứng (*Cohen's d*, *Rank-biserial r*) và khoảng tin cậy Bootstrap 95%. | Hiểu rõ vì sao *p-value* nhỏ hơn $10^{-100}$ khi $N > 247.000$ và không đồng nghĩa với độ lớn tác động; tự viết hàm `run_inference` và bổ sung thêm kích thước hiệu ứng để đánh giá thực chất mức giảm. |
| Gemini / Antigravity | Nhờ phản biện tính hợp lý của thiết kế Pre–Post, biểu đồ chuỗi thời gian và các kịch bản kiểm tra độ vững. | Tiếp thu 3 góp ý kỹ thuật quan trọng và tự sửa lại code: (1) tách đường trượt `rolling(3)` riêng Trước và Sau `08/2017` thay vì dùng `center=True` vắt ngang mốc thu phí; (2) đổi bảng màu Heatmap sang phân kỳ `RdBu_r` (`center=0`) để tách biệt ô tăng `+2,7` phút; (3) sửa lỗi điều kiện lọc ngày kết thúc Kịch bản 3 (`< "2019-02-01"`) và thêm kiểm chứng tỷ lệ `Fee > 0`. |
| Gemini / Antigravity | Nhờ rà soát tính nhất quán về cấp đề mục, định dạng số tiếng Việt và văn phong nhận định theo kế hoạch trình bày chung của nhóm. | Tự đối chiếu lại từng con số trong Markdown với output sau khi chạy lại toàn bộ notebook; chỉnh sửa các câu khẳng định nhân quả quá mức để nhất quán với hạn chế thiếu nhóm trạm đối chứng. |

### 1.3. Câu hỏi 6 (ML) — Dự báo điện năng tiêu thụ (`notebooks/4.1_regression.ipynb` & `src/features.py`)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
| Gemini / ChatGPT | Hỏi cách thiết kế đặc trưng lịch sử nhân quả (không rò rỉ dữ liệu tương lai tại thời điểm $t_i^{\text{start}}$) bằng `np.searchsorted` và cách đóng gói `ColumnTransformer` + `TimeSeriesSplit` trong `scikit-learn Pipeline`. | Tự xây dựng module `src/features.py` với cơ chế Waterfall Prior 3 tầng (`User EMA → Station EMA → Global Mean`) và tự viết unit test `test_no_temporal_leakage`. |
| Gemini / Antigravity | Nhờ rà soát lỗi rò rỉ biên tiềm ẩn trong `src/features.py` và gỡ lỗi tương thích thư viện khi chạy trên nhiều môi trường Python (`WSL` và `Anaconda Windows`). | Phát hiện trường hợp `End Date UTC == Start Date UTC` trên 12 phiên lỗi mốc giờ nên đã tự bổ sung hàm `_effective_end_ns` và nâng cấp unit test gây nhiễu cả các phiên đang sạc dở; sửa `root_mean_squared_error` thành `np.sqrt(mean_squared_error(...))` và tách `set_xticks` + `set_xticklabels` cho `boxplot` để chạy được trên mọi phiên bản `sklearn`/`matplotlib`. |
| Gemini / Antigravity | Hỏi cách cải thiện trực quan hóa (vị trí Legend trên Hình Q6.1B, căn nhãn trên Hình Q6.2) và làm rõ cách diễn giải `Station-Day WAPE`. | Tự chạy lại toàn bộ `4.1_regression.ipynb` từ đầu đến cuối, cập nhật lại các chỉ số mới (`Test 1 MAE = 3,577`, `WAPE = 20,56%`) vào phần kết luận và diễn giải chính xác chỉ số WAPE cộng gộp các phiên thực tế đến sạc trong ngày. |

### 1.4. Quy trình Git & Khung trình bày Slide (LaTeX Beamer)

| Công cụ (Tool) | Nội dung đã hỏi / yêu cầu (What was asked) | Cách sử dụng & chỉnh sửa lại (How it was used / changed) |
|---|---|---|
| Gemini / Antigravity | Hỏi xử lý cảnh báo `LF/CRLF`, xung đột file tạm khi merge Git, thoát trình soạn thảo Vim khi `git merge` và gợi ý khung LaTeX Beamer theo yêu cầu đồ án. | Tự thực hiện các thao tác Git theo nhánh thành viên (`Tan → main`); tự tùy biến màu sắc, bố cục file tách rời (`main.tex` + `Tan.tex`), tự xuất ảnh từ notebook và kiểm tra đối chiếu số liệu trên từng slide. |

---

## Phần 2: Nhật ký của Nguyễn Việt Thái (MSSV: 24120441)

*Phạm vi phụ trách: `notebooks/03_exploring_data.ipynb` (phối hợp EDA với Nguyễn Nhật Tân), `notebooks/04_question1.ipynb` (Câu hỏi 1) và `notebooks/04_question2.ipynb` (Câu hỏi 2).*


### 2.1. Khám phá dữ liệu (`notebooks/03_exploring_data.ipynb`)

| Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng & chỉnh sửa lại |
|---|---|---|
| ChatGPT – Codex | Nhờ lập danh sách kiểm tra EDA: đơn vị của một dòng, số bản ghi, bản ghi trùng, kiểu dữ liệu và cờ thời lượng không hợp lệ. | Cùng Tân đối chiếu số dòng của file processed với notebook tiền xử lý; tách mẫu dùng để mô tả toàn bộ phiên khỏi mẫu dùng cho phép tính thời lượng. Giữ `invalid_duration` để lọc theo từng phép phân tích thay vì bỏ mọi phiên có cờ khỏi toàn bộ EDA. |
| ChatGPT – Codex | Hỏi khi nào nên dùng trung vị/IQR thay cho trung bình/độ lệch chuẩn và cách vẽ histogram khi vài phiên có giá trị rất lớn. | Cùng Tân kiểm tra phân phối `Energy (kWh)`, thời lượng và `Fee`; chỉ giới hạn phần **hiển thị** ở phân vị 99, giữ nguyên dữ liệu để xem riêng ngoại lai bằng IQR và đối chiếu thời điểm, công suất suy ra. |
| ChatGPT – Codex | Hỏi cách dùng bảng chéo để kiểm tra `Port Type` với `Plug Type`, và cách phát hiện các nhãn địa chỉ khác nhau có thể chỉ cùng một nơi. | Đọc bảng chéo trước khi nhận xét về loại cổng; chuẩn hóa chữ hoa, dấu chấm và khoảng trắng để tìm biến thể `528 High St`. Giữ giá trị gốc và đối chiếu thêm tên trạm, tọa độ trước khi đề xuất gộp địa điểm cho Q1–Q2. |
| ChatGPT – Codex | Hỏi cú pháp `dt.to_period('M')`, `pivot_table` và cách chọn trục thời gian để xem số phiên theo tháng, thứ và giờ bắt đầu. | Dùng giờ địa phương cho các biểu đồ hành vi theo lịch; kiểm tra tổng số phiên trong các nhóm với mẫu đầu vào. Khi nhận xét xu hướng, nêu rõ năm 2011 chỉ có dữ liệu từ giữa năm và không coi số tên trạm là số cổng đang hoạt động. |
| ChatGPT – Codex | Nhờ giải thích cách tính tỷ lệ thiếu theo năm bằng `groupby` và cách đọc hai ma trận tương quan Pearson/Spearman. | Đối chiếu số phiên thiếu của `EVSE ID`, `System S/N`, `Model Number` theo từng năm với tổng mẫu. Khi viết nhận xét, nêu rõ thiếu dữ liệu tập trung ở giai đoạn đầu; không xem tương quan của các biến được tính từ nhau là bằng chứng nhân quả. |

### 2.2. Q1 — Lượt sạc trên mỗi mã cổng (`notebooks/04_question1.ipynb`)

| Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng & chỉnh sửa lại |
|---|---|---|
| ChatGPT – Codex | Hỏi cách dùng `groupby` để tính số phiên trên mỗi mã cổng theo tháng/năm và vì sao mẫu số theo năm khác tổng số cổng–tháng. | Chuẩn hóa MAC rồi ghép với `Port Number`; xuất riêng số phiên, số mã xuất hiện và tỷ số để kiểm tra phép chia. Tính thêm tỷ số theo cổng–tháng và ghi rõ mã có bản ghi không đồng nghĩa cổng vật lý hoạt động suốt kỳ. |
| ChatGPT – Codex | Nhờ rà soát cách so sánh 2015–2016 và 2019–2020 để tránh nhầm thay đổi của mạng lưới với thay đổi trên cùng tập cổng. | Lấy giao mã giữa hai năm, kiểm tra tiếp nhóm có bản ghi đủ 12 tháng và nhóm gắn với một địa điểm; đối chiếu tổng phiên ở từng bước. Trình bày các kịch bản riêng vì mức biến động chung không đại diện cho mọi mã cổng. |
| ChatGPT – Codex | Hỏi nên kiểm tra những bằng chứng nào trước khi gộp biến thể địa chỉ và cách thể hiện số mã cổng thay đổi trên biểu đồ xu hướng. | Đối chiếu tên trạm, EVSE ID, ngày ghi nhận và tọa độ; giữ riêng MAC từng xuất hiện ở Hamilton/Bryant. Với hình theo tháng, đặt tỷ số và số mã cổng trên hai trục con cùng mốc thời gian để người đọc thấy mẫu số biến động. |

### 2.3. Q2 — Cổng cùng có phiên (`notebooks/04_question2.ipynb`)

| Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng & chỉnh sửa lại |
|---|---|---|
| ChatGPT – Codex | Hỏi cách dùng `searchsorted` và mảng hiệu để đếm các khoảng phiên `[bắt đầu, kết thúc)` trên lưới 15 phút, kể cả lúc đổi giờ mùa. | So khoảng thời gian bằng UTC, tạo lưới theo `America/Los_Angeles` và chỉ đếm mỗi khóa cổng một lần ở mỗi mốc. Loại khoảng có thời lượng không đáng tin rồi kiểm tra số mốc có tử số vượt mẫu số. |
| ChatGPT – Codex | Nhờ kiểm tra trường hợp đổi MAC hoặc đổi cách ghi địa chỉ làm một cổng bị đếm hai lần trong cùng tháng. | Dùng ánh xạ địa điểm đã đối chiếu ở Q1 và nối mã cổng khi có bằng chứng EVSE, tên trạm, thời điểm, tọa độ. Kiểm tra số phiên trước/sau ánh xạ và dùng cùng khóa cổng liên kết cho cả số cổng đang có phiên lẫn mẫu số tháng. |
| ChatGPT – Codex | Hỏi cách chọn ngưỡng 80%, so sánh các địa điểm có số tháng đủ điều kiện khác nhau và trình bày heatmap rõ ràng. | Chỉ xếp hạng chung các địa điểm–năm có ít nhất 4 khóa cổng ở cả 12 tháng; báo số giờ đạt ngưỡng cùng số giờ được xét. So kết quả ở 70%–90% và lưới 5 phút; tách ô thiếu điều kiện khỏi ô 0 giờ, giữ hai chữ số thập phân cho số giờ. |

---

## Phần 3: Nhật ký của Phan Anh Tuấn (MSSV: 23120187)

*Phạm vi phụ trách: `notebooks/01_collecting_data.ipynb` (thu thập dữ liệu), phối hợp xây dựng `notebooks/02_preprocessing_data.ipynb` (tiền xử lý dữ liệu), `notebooks/04_question3.ipynb` (Q3 — bối cảnh thời gian và mức tiêu thụ năng lượng) và `notebooks/04_question4.ipynb` (Q4 — thời gian chiếm dụng cổng sạc không sinh điện giữa các trạm).*

### 3.1. Thu thập dữ liệu (`notebooks/01_collecting_data.ipynb`)

| Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng & chỉnh sửa lại |
|---|---|---|
| ChatGPT | Tra cứu cách tổ chức quy trình tải bộ dữ liệu từ Kaggle bằng Python, lưu dữ liệu gốc vào thư mục `data/raw` và đọc CSV bằng pandas. | Notebook sử dụng `kagglehub` để tải dataset, sau đó sao chép tệp vào `data/raw`. Dữ liệu raw được giữ nguyên, không chỉnh sửa trực tiếp; nhóm tự kiểm tra danh sách tệp, kích thước dữ liệu và cấu trúc 259.415 dòng × 33 cột trước khi chuyển sang tiền xử lý. |
| ChatGPT | Hỗ trợ hệ thống hóa các thông tin cần mô tả về nguồn dữ liệu: bối cảnh, đơn vị quan sát, thời gian thu thập, nguồn đăng tải và giấy phép sử dụng. | Tự đối chiếu thông tin giữa Kaggle và cổng dữ liệu mở của Thành phố Palo Alto; phân biệt nguồn đăng lại với nguồn dữ liệu ban đầu. Phần giấy phép được diễn đạt thận trọng: nhãn U.S. Government Works trên Kaggle chưa đủ để kết luận quyền áp dụng cho dữ liệu của chính quyền địa phương. Nhóm tự bổ sung liên kết nguồn và điều khoản sử dụng vào notebook. |
| ChatGPT | Hỏi cách trình bày quy trình thu thập sao cho có thể tái lập và không làm thay đổi dữ liệu nguồn. | Tách rõ bước tải, kiểm tra tệp, sao chép và đọc dữ liệu. Giữ dữ liệu gốc trong `data/raw` để các notebook sau sử dụng và có thể truy xuất lại nguồn. |

### 3.2. Tiền xử lý dữ liệu (`notebooks/02_preprocessing_data.ipynb`)

| Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng & chỉnh sửa lại |
|---|---|---|
| ChatGPT | Hỏi cách kiểm tra tổng quan chất lượng dữ liệu trước khi làm sạch, gồm kiểu dữ liệu, giá trị thiếu, giá trị phân biệt và bản ghi trùng. | Xây dựng các bước kiểm tra ban đầu; chỉ loại 4 dòng trùng lặp hoàn toàn trên tất cả thuộc tính. Các dòng chỉ giống nhau một phần được giữ lại vì có thể là những phiên sạc khác nhau. |
| ChatGPT | Tra cứu cách chuẩn hóa dữ liệu văn bản, chuyển đổi cột ngày giờ và thời lượng, đồng thời giữ nguyên mã định danh và mã bưu chính. | Loại khoảng trắng thừa ở đầu/cuối chuỗi; chuyển các cột thời điểm sang `datetime`, thời lượng sang `timedelta`; đọc mã định danh và mã bưu chính dưới dạng chuỗi để không làm mất định dạng. Không tự ý gộp các nhãn gần giống nhau nếu chưa có bằng chứng. |
| ChatGPT | Hỏi cách xử lý giá trị thiếu ở các cột phân loại và thời gian khi không có đủ thông tin để suy ra giá trị thật. | Không xóa hàng loạt hoặc điền giá trị mặc định cho mọi cột. Bổ sung 9 giá trị `Port Type` còn thiếu dựa trên quan hệ đã kiểm tra với `Plug Type`; gán `Unknown` cho 1.788 ô thiếu của `Currency` và `Missing` cho 248 ô thiếu của `Ended By`. Giữ 209 giá trị thiếu của `Transaction Date (Pacific Time)` dưới dạng `NaT` và giữ các giá trị thiếu khác chưa đủ căn cứ để suy diễn. |
| ChatGPT | Nhờ giải thích cách kiểm tra tính hợp lệ của giá trị số, tọa độ, thứ tự thời gian và quan hệ giữa `Charging Time` với `Total Duration`. | Tự kiểm tra giá trị âm, giá trị 0 và phạm vi tọa độ; giữ `Fee = 0` vì có thể là phiên không thu phí. Chuẩn hóa `Start Date` và `End Date` về UTC trong các cột mới, không ghi đè cột gốc. Đánh dấu 45 phiên có `Charging Time > Total Duration` bằng `invalid_duration` thay vì tự sửa hoặc xóa. |
| ChatGPT | Hỏi cách đối chiếu thời lượng được ghi nhận với khoảng thời gian tính từ hai mốc UTC và cách xử lý các trường hợp sai lệch. | Tính độ lệch để nhận diện các phiên cần kiểm tra; dùng ngưỡng trên 60 giây để báo cáo. Không tự điều chỉnh thời lượng hoặc xóa các phiên sai lệch vì chưa đủ căn cứ xác định nguyên nhân. Sau tiền xử lý, nhóm ghi nhận 431 phiên lệch trên 60 giây và để việc lọc dữ liệu cho từng câu hỏi phân tích quyết định. |
| ChatGPT | Hỗ trợ rà soát thứ tự các bước tiền xử lý và cách kiểm tra dữ liệu sau khi biến đổi. | Tổ chức notebook theo quy trình từ nạp dữ liệu, đánh giá ban đầu, chuẩn hóa, xử lý trùng, chuyển kiểu, xử lý thiếu, kiểm tra bất thường đến xuất dữ liệu. Tự chạy lại các bước và đối chiếu số dòng, số cột, kiểu dữ liệu và giá trị thiếu trước khi xuất `data/processed/EVChargingStationUsage_processed.csv`. |

### 3.3. Q3 — Bối cảnh thời gian và mức tiêu thụ năng lượng (`notebooks/04_question3.ipynb`)

| Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng & chỉnh sửa lại |
|---|---|---|
| ChatGPT | Hỏi cách ghép phiên sạc với thông tin ngày lễ/ngày nghỉ và phân loại ngày theo thời điểm bắt đầu phiên. | Ghép dữ liệu lịch theo ngày địa phương, kiểm tra số dòng và tỷ lệ ghép thành công; dùng cùng quy tắc phân loại ngày khi so sánh mức tiêu thụ năng lượng giữa các nhóm. |
| ChatGPT | Hỏi cách so sánh `Energy (kWh)` giữa ngày làm việc, cuối tuần và ngày lễ khi phân phối lệch phải. | Dùng thống kê mô tả và kiểm định phi tham số phù hợp; trình bày cỡ mẫu, trung vị và các phân vị để kết quả không phụ thuộc riêng vào trung bình. |
| ChatGPT | Nhờ gợi ý cách xem xét khác biệt theo trạm, loại cổng và giờ bắt đầu, cũng như thể hiện độ bất định. | Phân tích riêng theo các nhóm này và dùng bootstrap cho một số ước lượng; tự đối chiếu các kết quả với mẫu thực tế và nêu giới hạn khi nhóm có ít phiên. |

### 3.4. Q4 — Thời gian chiếm dụng cổng sạc không sinh điện giữa các trạm (`notebooks/04_question4.ipynb`)

| Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng & chỉnh sửa lại |
|---|---|---|
| ChatGPT | Hỏi cách tính thời gian và tỷ lệ phiên chiếm dụng cổng nhưng không phát sinh sạc từ `Total Duration` và `Charging Time`. | Tạo `non_charging_time` và `non_charging_ratio`; kiểm tra thời lượng không hợp lệ trước khi đưa vào từng phân tích, đồng thời ghi rõ mẫu được sử dụng. |
| ChatGPT | Hỏi nên mô tả và so sánh khác biệt giữa các trạm thế nào khi thời lượng có phân phối lệch và nhiều ngoại lai. | Đặt trung vị và IQR bên cạnh các thống kê khác, báo số phiên mỗi trạm và xem xét khác biệt theo loại cổng và khung giờ bắt đầu. |
| ChatGPT | Nhờ gợi ý cách kiểm tra độ ổn định của thứ hạng trạm dưới các quy tắc xử lý ngoại lai khác nhau. | Đối chiếu kết quả trên dữ liệu hợp lệ, sau lọc IQR và sau giới hạn theo phân vị; xem xét thêm ảnh hưởng của người dùng lặp lại để tránh diễn giải thứ hạng như đặc điểm cố định của mọi tài xế tại trạm. |




