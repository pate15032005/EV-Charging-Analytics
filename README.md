# EV Charging Analytics

Dự án cuối kỳ môn **CSC17104 – Programming for Data Science**. Nhóm phân tích dữ liệu các phiên sạc xe điện tại Palo Alto, California, giai đoạn 07/2011–12/2020.

**Mã nguồn dự án:** [GitHub – EV-Charging-Analytics](https://github.com/pate15032005/EV-Charging-Analytics)

## Thành viên và phân công

| Thành viên | MSSV | Câu hỏi phụ trách | Công việc khác |
| --- | --- | --- | --- |
| Nguyễn Việt Thái | 24120441 | Q1, Q2 | Phối hợp với Tân khám phá dữ liệu; tạo `environment.yml` và viết `README.md`. |
| Phan Anh Tuấn | 23120187 | Q3, Q4 | Thu thập và tiền xử lý dữ liệu. |
| Nguyễn Nhật Tân | 24120437 | Q5, Q6 | Phối hợp với Thái khám phá dữ liệu; lên bố cục slide thuyết trình. |

Phân công xác định người phụ trách chính; các thành viên có thể hỗ trợ và phối hợp lẫn nhau khi cần, không bắt buộc mỗi người tự hoàn thiện toàn bộ phần việc được giao.

Cả ba thành viên cùng đóng góp nội dung slide thuyết trình.

## Bộ dữ liệu

- **Đối tượng:** Mỗi dòng là một phiên sạc xe điện được ghi nhận tại Palo Alto. Dữ liệu gồm thời điểm, thời lượng, điện năng, vị trí trạm và thông tin cổng sạc.
- **Nguồn gốc:** [Cổng dữ liệu mở của Thành phố Palo Alto](https://data.paloalto.gov/datasets/194693/electric-vehicle-charging-station-usage-july-2011-dec-2020/). Nhóm tải [bản đăng lại trên Kaggle](https://www.kaggle.com/datasets/venkatsairo4899/ev-charging-station-usage-of-california-city) của Venkatasai Rao Dheekonda, phiên bản 3.
- **Phạm vi:** 07/2011–12/2020. Theo notebook thu thập dữ liệu, tệp CSV gốc có 259.415 dòng và 33 cột.
- **Giấy phép và điều kiện sử dụng:** Kaggle gắn nhãn *U.S. Government Works* cho bản đăng lại. Nhóm sử dụng dữ liệu cho mục đích học tập, dẫn nguồn gốc và bản đăng lại, đồng thời tham chiếu [điều khoản dữ liệu mở của Thành phố Palo Alto](https://www.paloalto.gov/Departments/Information-Technology/Open-Data-Portal/Terms-of-Use). Chi tiết và giới hạn nguồn dữ liệu nằm trong [`01_collecting_data.ipynb`](notebooks/01_collecting_data.ipynb).

### Phân tích công khai liên quan

Ba notebook dưới đây được liệt kê trong [tab Code của bộ dữ liệu trên Kaggle](https://www.kaggle.com/datasets/venkatsairo4899/ev-charging-station-usage-of-california-city/code). Nhóm đối chiếu hai notebook đã đọc với câu hỏi của dự án; notebook còn lại được ghi nhận nhưng chưa đánh giá nội dung.

1. **[EV_IEEE_final](https://www.kaggle.com/code/mennaelsayed1/ev-ieee-final).** Notebook này thống kê số phiên và điện năng theo giờ, khảo sát thời gian không sạc, kiểm định quan hệ giữa giờ, thời gian sạc và điện năng, đồng thời thử dự báo `Energy (kWh)` bằng Random Forest. Chủ đề có giao với Q2–Q4 và Q6, nhưng câu hỏi của nhóm khác ở mức đo và cách kiểm tra: Q2 tính số cổng cùng có phiên tại từng địa điểm theo ngưỡng 80%, thay vì đếm phiên theo giờ; Q3 so sánh điện năng theo ngày làm việc, cuối tuần và ngày lễ trong các nhóm trạm, loại cổng và giờ; Q4 so sánh giữa các trạm và kiểm tra độ ổn định thứ hạng, thay vì kiểm định một ngưỡng thời gian không sạc chung. Với Q6, notebook công khai dùng cả thời lượng, thời gian sạc và các cột tiết kiệm môi trường để dự báo điện năng, rồi chia train/test ngẫu nhiên; nhóm chỉ dùng thông tin có lúc bắt đầu phiên và chia tập theo thời gian.

2. **[U4_notebook_electrolineras](https://www.kaggle.com/code/luisroah/u4-notebook-electrolineras).** Notebook này có trong tab Code nhưng sử dụng ngôn ngữ mà nhóm chưa đọc được. Nhóm chưa đối chiếu câu hỏi và phương pháp của notebook này, nên không khẳng định nó khác hay trùng với Q1–Q6.

3. **[Insights from Palo Alto's EV Charging Data](https://www.kaggle.com/code/prasaddevh/insights-from-palo-alto-s-ev-charging-data).** Notebook này mô tả số phiên theo năm, tháng, ngày trong tuần; thời gian không sạc theo loại cổng; tổng điện năng theo địa điểm và một số đặc điểm người dùng. Phần thống kê theo thời gian gần Q1 nhưng Q1 chuẩn hóa số phiên theo số cổng có bản ghi và đối chiếu cùng nhóm cổng qua các năm. Phần ngày làm việc/cuối tuần ở notebook công khai đếm **số phiên**, còn Q3 so sánh **điện năng mỗi phiên**, thêm nhóm ngày lễ và phân tầng theo trạm, loại cổng, giờ. Phần thời gian không sạc gần Q4 nhưng Q4 xếp hạng từng trạm và kiểm tra độ nhạy với phiên ngắn, giá trị cực đoan và người dùng lặp lại.

Trong hai notebook đã đọc, nhóm không thấy phân tích riêng về thay đổi trước/sau chính sách thu phí 08/2017 như Q5

## Câu hỏi nghiên cứu

| Câu | Người phụ trách | Nội dung | Notebook |
| --- | --- | --- | --- |
| Q1 | Nguyễn Việt Thái | Số phiên sạc ghi nhận trên mỗi cổng thay đổi thế nào theo tháng và năm trong 2012–2020? Nhóm cổng xuất hiện ở cả hai năm có biến động cùng chiều với toàn mạng không? | [`04_question1.ipynb`](notebooks/04_question1.ipynb) |
| Q2 | Nguyễn Việt Thái | Địa điểm và khung giờ nào trong 2012–2020 thường có ít nhất 80% số cổng có bản ghi trong tháng cùng đang có phiên sạc? | [`04_question2.ipynb`](notebooks/04_question2.ipynb) |
| Q3 | Phan Anh Tuấn | Điện năng mỗi phiên khác nhau thế nào giữa ngày làm việc, cuối tuần và ngày lễ? Sự khác biệt còn xuất hiện khi xét riêng trạm, loại cổng và giờ bắt đầu không? | [`04_question3.ipynb`](notebooks/04_question3.ipynb) |
| Q4 | Phan Anh Tuấn | Thời gian và tỷ lệ không ghi nhận sạc khác nhau thế nào giữa các trạm? Thứ hạng các trạm có ổn định qua các cách xử lý ngoại lệ không? | [`04_question4.ipynb`](notebooks/04_question4.ipynb) |
| Q5 | Nguyễn Nhật Tân | Chính sách thu phí từ 08/2017 đi cùng thay đổi nào về thời gian không ghi nhận sạc, theo khu vực và khung giờ? | [`04_question5.ipynb`](notebooks/04_question5.ipynb) |
| Q6 (ML) | Nguyễn Nhật Tân | Dùng thông tin có tại thời điểm bắt đầu phiên, mô hình dự báo điện năng của từng phiên và tổng điện năng theo trạm–ngày chính xác đến mức nào? | [`04_question6_ML.ipynb`](notebooks/04_question6_ML.ipynb) |


### Checklist tiêu chí chiều sâu D1–D6

| Câu | D1 - Kết hợp dữ liệu | D2 - Thời gian | D3 - Biến phát sinh | D4 - Kiểm soát yếu tố khác | D5 - Độ bất định | D6 - Kiểm tra độ vững |
| --- | --- | --- | --- | --- | --- | --- |
| Q1 | — | Theo tháng/năm, so sánh qua năm | Tính phiên trên mỗi mã MAC–cổng | Đối chiếu cùng nhóm mã cổng | — | Thử mẫu số, độ phủ tháng và nhóm cùng địa điểm |
| Q2 | — | Khoảng phiên trên lưới 15 phút | Tỷ lệ cổng cùng có phiên | — | — | Thử mẫu số, ngưỡng và lưới thời gian |
| Q3 | Ghép lịch ngày lễ California, kiểm tra kết quả ghép | Phân nhóm ngày và giờ địa phương | — | Phân tích theo trạm, loại cổng, giờ | Kiểm định và Bootstrap | — |
| Q4 | — | — | Tạo thời gian và tỷ lệ không ghi nhận sạc | Phân tầng theo loại cổng × giờ bắt đầu | Kiểm định và Bootstrap theo cụm người dùng | Loại phiên ngắn, Winsorize, kiểm tra người dùng lặp lại |
| Q5 | — | Chuỗi tháng và so sánh trước–sau | Tạo thời gian/tỷ lệ không ghi nhận sạc | Khu vực, khung giờ và nhóm trạm cố định | Kiểm định, kích thước hiệu ứng và khoảng tin cậy | Thay đổi cửa sổ thời gian, xử lý ngoại lai và giới hạn giai đoạn |
| Q6 (ML) | — | — | — | — | — | — |

## Phát hiện chính

- **Lượt sạc trên mỗi mã cổng giảm mạnh trong năm 2020:** Tỷ số trên toàn mạng giảm **63,99%** so với 2019. Khi giữ cùng **53 mã MAC–cổng** có bản ghi ở cả hai năm, tổng số phiên vẫn giảm từ **44.957 xuống 18.888** (**57,99%**). Mã có phiên ghi nhận không đồng nghĩa với cổng vật lý hoạt động liên tục. ([Q1](notebooks/04_question1.ipynb))
- **Nhiều cổng cùng có phiên nhất tại 520 Webster St năm 2016:** Trong **28 cặp địa điểm–năm** đủ điều kiện cả 12 tháng, địa điểm này có **3.302,25 giờ** (khoảng **37,6%** năm) mà ít nhất **5/6 khóa cổng** cùng có phiên. Chỉ số dựa trên khoảng thời gian cắm xe, không đo thời gian truyền điện hay số xe phải chờ. ([Q2](notebooks/04_question2.ipynb))
- **Phiên bắt đầu vào ngày làm việc dùng nhiều điện hơn cuối tuần:** Trung vị là **7,098 so với 6,046 kWh/phiên**, chênh **1,052 kWh** (**17,4%** so với cuối tuần). Xu hướng này xuất hiện ở **26/33 trạm** đủ điều kiện phân tích và ở cả cổng Level 1 lẫn Level 2. ([Q3](notebooks/04_question3.ipynb))
- **Phát hiện bất ngờ — thứ hạng trạm nhạy với người dùng lặp lại:** MPL #2 và MPL #3 đứng đầu về trung vị tỷ lệ thời gian không ghi nhận sạc, nhưng sau khi loại **hai người dùng có nhiều phiên nhất tại mỗi trạm**, tỷ lệ giảm lần lượt từ **3,29% xuống 0,76%** và từ **3,24% xuống 1,21%**. Hai người dùng này chiếm khoảng **26%** số phiên tại mỗi trạm, nên thứ hạng không đại diện cho mọi tài xế. ([Q4](notebooks/04_question4.ipynb))
- **Thời gian không ghi nhận sạc giảm sau mốc thu phí 08/2017:** Trung bình toàn mạng giảm từ **39,40 xuống 18,98 phút/phiên** (**51,81%**) khi so sánh trước và sau mốc thu phí, với dữ liệu sau mốc được xét đến **02/2020**. Nhóm cố định **27 trạm** cũng giảm **20,07 phút/phiên**. Đây là mối liên hệ theo thời gian; phân tích không có nhóm đối chứng để kết luận thu phí là nguyên nhân. ([Q5](notebooks/04_question5.ipynb))
- **Lịch sử phiên giúp dự báo năng lượng, nhưng hiệu quả thấp hơn với người dùng mới và phiên tiêu thụ lớn:** Mô hình hỗ trợ dự báo năng lượng ở cấp phiên và trạm–ngày, nhưng chưa thay thế dự báo công suất tức thời hay điều độ lưới điện. ([Q6](notebooks/04_question6_ML.ipynb))

## Chạy lại dự án

Các đường dẫn trong phần lớn notebook được tính từ thư mục `notebooks/`. Chạy JupyterLab từ thư mục này để các lệnh đọc `../data/...` hoạt động đúng.

1. Từ thư mục gốc của dự án, tạo và kích hoạt môi trường:

   ```bash
   conda env create -f environment.yml
   conda activate ev-charging-analytics
   ```

2. Mở JupyterLab trong thư mục notebook:

   ```bash
   cd notebooks
   jupyter lab
   ```

3. Chọn kernel của môi trường `ev-charging-analytics` và chạy các notebook theo thứ tự:

   1. `01_collecting_data.ipynb` — tải bản dữ liệu Kaggle bằng `kagglehub`, lưu thành `data/raw/EVChargingStationUsage.csv`.
   2. `02_preprocessing_data.ipynb` — tạo `data/processed/EVChargingStationUsage_processed.csv`.
   3. `03_exploring_data.ipynb` — khám phá dữ liệu đã xử lý.
   4. `04_question1.ipynb` đến `04_question5.ipynb` — trả lời Q1–Q5.
   5. `04_question6_ML.ipynb` — trả lời câu hỏi học máy Q6; notebook này dùng thêm `src/features.py`.

Hai tệp CSV trong `data/raw/` và `data/processed/` không được đưa lên Git vì dung lượng lớn. Bắt đầu từ notebook thu thập dữ liệu để tạo lại chúng.
