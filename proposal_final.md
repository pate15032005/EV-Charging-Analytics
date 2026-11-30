# Tóm tắt 6 Câu hỏi Nghiên cứu & Tiêu chí Đáp ứng (CSC17104)

**Chủ đề xuyên suốt (Central Narrative):**  
> *"Từ Miễn Phí Đến Thu Phí: Giải mã Áp lực Hạ tầng, Hành vi Đậu lì và Khả năng Dự báo Phụ tải tại Mạng lưới Trạm sạc Palo Alto"*

Mạch truyện được chia làm 3 hồi liên kết chặt chẽ: **Bức tranh vĩ mô (Q1)** $\rightarrow$ **Giải phẫu điểm nghẽn & Chính sách (Q2, Q3, Q4)** $\rightarrow$ **Dự báo vận hành tại thời điểm cắm sạc (Q5, Q6)**.

---

## Hồi 1: Bức tranh Vĩ mô — Mạng lưới đang mở rộng hay quá tải?

### Q1 — Lượt sạc trên mỗi cổng khi mạng lưới mở rộng (Thái — Non-ML)

* **Câu hỏi nghiên cứu:** Khi mạng lưới trạm sạc Palo Alto mở rộng từ 2012 đến 2020, số lượt sạc ghi nhận trên mỗi cổng (`sessions_per_active_port`) thay đổi ra sao theo tháng và năm? Ở những giai đoạn tăng hoặc giảm mạnh nhất, các cổng đã có bản ghi từ trước có thay đổi tương tự không?
* **Người quan tâm & Quyết định hỗ trợ:** *Đơn vị quản lý và quy hoạch mạng lưới trạm sạc Palo Alto* — giúp xác định bước tiếp theo trước các đợt mở rộng hạ tầng (khảo sát bổ sung năng lực ở trạm cũ, kiểm tra trạm mới, hay điều chỉnh dự báo đầu tư).
* **Định nghĩa phép đo:** Một cổng được nhận diện bằng cặp `MAC Address` và `Port Number`. Phân tích chính dùng các năm đầy đủ 2012–2020 (năm 2011 trình bày riêng vì thiếu 7 tháng đầu).
* **Tiêu chí thỏa mãn & Cách thực hiện:**
  * **D2 (Reshaping & time):** Tổng hợp số phiên và số cổng theo tháng; tính mức thay đổi so với cùng tháng năm trước (YoY) và xác định giai đoạn biến động mạnh bằng một quy tắc thống nhất cho toàn chuỗi.
  * **D3 (Derived variables):** Xây dựng biến `sessions_per_active_port` (tổng số phiên ghi nhận chia cho số cổng có ít nhất một phiên trong kỳ) và báo cáo đầy đủ cả tử số lẫn mẫu số.
  * **D4 (Controlling for a confounder):** So sánh nhóm cổng đã tồn tại ở cả hai năm liên tiếp (cohort comparison) và đối chiếu cùng tháng để kiểm soát biến nhiễu từ việc lắp đặt thêm cổng mới và yếu tố mùa vụ.
  * **D5 (Quantifying uncertainty):** Tính khoảng tin cậy bootstrap theo khối thời gian hoặc cụm cổng cho mức chênh lệch lượt sạc giữa các giai đoạn, báo cáo độ lớn thay đổi kèm giá trị $p$.
  * **D6 (Robustness check):** Kiểm tra độ vững của kết luận khi tổng hợp theo tháng so với quý, và khi lọc chỉ giữ các cổng có ít nhất 5 phiên trong kỳ.

---

## Hồi 2: Giải phẫu Điểm nghẽn — Yếu tố nào chi phối hành vi & áp lực trạm?

### Q2 — Bối cảnh lịch & Mức tiêu thụ năng lượng (Tuấn — Non-ML)

* **Câu hỏi nghiên cứu:** Lượng điện tiêu thụ trên mỗi phiên sạc (`Energy (kWh)`) khác biệt ra sao giữa ngày làm việc thông thường, cuối tuần và ngày lễ/kỳ nghỉ học thuật, sau khi kiểm soát vị trí trạm, loại cổng sạc và khung giờ trong ngày?
* **Người quan tâm & Quyết định hỗ trợ:** *Đơn vị vận hành lưới điện và quản lý trạm sạc* — hỗ trợ điều chỉnh kế hoạch phân bổ công suất và chuẩn bị nguồn cung vào các dịp lễ/cuối tuần so với ngày đi làm thông thường.
* **Tiêu chí thỏa mãn & Cách thực hiện:**
  * **D1 (Combining data):** Ghép nối (merge) bảng dữ liệu phiên sạc với bảng dữ liệu lịch ngày lễ công cộng Mỹ/bang California và lịch nghỉ học thuật Đại học Stanford (`external_calendar.csv`) theo ngày bắt đầu sạc; báo cáo số dòng trước/sau merge và tỷ lệ khớp.
  * **D2 (Reshaping & time):** Chuẩn hóa mốc thời gian về múi giờ địa phương (`America/Los_Angeles`) và phân tách dữ liệu theo các chế độ thời gian (`Workday`, `Weekend`, `Holiday/Break`).
  * **D4 (Controlling for a confounder):** Phân tầng và kiểm soát các biến gây nhiễu gồm vị trí trạm sạc, loại cổng sạc (`Port Type`) và khung giờ trong ngày.
  * **D5 (Quantifying uncertainty):** Sử dụng kiểm định phi tham số và khoảng tin cậy bootstrap để định lượng sự chênh lệch trung vị/trung bình lượng điện tiêu thụ giữa các nhóm ngày.

### Q3 — Thời gian chiếm dụng cổng sạc không sinh điện giữa các trạm (Tuấn — Non-ML)

* **Câu hỏi nghiên cứu:** Mức độ chiếm dụng cổng sạc không sinh điện (`non_charging_time` và `non_charging_ratio`) chênh lệch ra sao giữa các trạm sạc, và thứ hạng các trạm bị chiếm dụng nhiều nhất có giữ vững qua các quy tắc xử lý ngoại lệ khác nhau?
* **Người quan tâm & Quyết định hỗ trợ:** *Đơn vị quản lý hạ tầng trạm sạc* — khoanh vùng các điểm nóng (bottleneck stations) thường xuyên bị xe đỗ chiếm chỗ sau khi sạc để ưu tiên lắp thêm trụ hoặc áp dụng cảnh báo.
* **Tiêu chí thỏa mãn & Cách thực hiện:**
  * **D3 (Derived variables):** Tạo 2 biến phái sinh `non_charging_time = Total Duration - Charging Time` và `non_charging_ratio = non_charging_time / Total Duration` kèm các bước kiểm tra tính hợp lệ (loại bỏ giá trị âm/bất hợp lý).
  * **D4 (Controlling for a confounder):** So sánh sự khác biệt giữa các trạm sau khi kiểm soát loại cổng sạc và khung giờ trong ngày.
  * **D5 (Quantifying uncertainty):** Tính khoảng tin cậy cho các phân vị (median/IQR) và thực hiện kiểm định thống kê giữa các nhóm trạm.
  * **D6 (Robustness check):** Đánh giá độ ổn định của thứ hạng trạm qua 3 kịch bản xử lý ngoại lệ: (1) giữ nguyên toàn bộ dữ liệu hợp lệ, (2) lọc theo quy tắc IQR, và (3) giới hạn theo ngưỡng phân vị (percentile).

### Q4 — Tác động của chính sách thu phí đến thời gian chiếm chỗ không sạc (Tân — Non-ML)

* **Câu hỏi nghiên cứu:** Chính sách thu phí (từ ngày `01/08/2017`) đã ảnh hưởng đến thời gian chiếm chỗ không sạc (`idle_time_hours`) tại Palo Alto như thế nào qua các kỳ thời gian? Sự thay đổi này là do tác động thực sự của chính sách, hay do sự dịch chuyển về khu vực (`Postal Code`) và khung giờ sạc?
* **Người quan tâm & Quyết định hỗ trợ:** *Thành phố Palo Alto & Đơn vị vận hành (ChargePoint)* — đánh giá hiệu quả thực tế của đòn bẩy giá cước nhằm tối ưu hóa biểu giá/phí phạt chiếm chỗ (*Progressive Idle Fee*) để tăng vòng quay cổng sạc mà không cần đầu tư thêm phần cứng.
* **Tiêu chí thỏa mãn & Cách thực hiện:**
  * **D2 (Reshaping & time):** Quy đổi múi giờ `America/Los_Angeles`, giới hạn dữ liệu trước `01/03/2020` (loại bỏ `11,551` phiên nhiễu do đại dịch COVID-19), lấy mẫu lại theo tháng (`resample('MS')`) và tính cửa sổ trượt 3 tháng (`rolling(3).mean()`) cho thời gian chiếm chỗ trung bình và tỷ lệ phiên chiếm chỗ nghiêm trọng (`> 30 phút`).
  * **D4 (Controlling for a confounder):** Phân tầng ma trận `Postal Code` $\times$ `Time_Slot` và cô lập **Cohort 27 trạm sạc hoạt động xuyên suốt** cả hai giai đoạn trước và sau thu phí để loại trừ biến nhiễu do mở rộng trạm mới.
  * **D5 (Quantifying uncertainty):** Áp dụng kiểm định phi tham số **Mann-Whitney U test**, ước lượng khoảng tin cậy **Bootstrap 95% CI** (1.000 lần tái lấy mẫu) và đo độ lớn hiệu ứng (*Cohen's d*).
  * **D6 (Robustness check):** Kiểm chứng độ bền vững của kết luận qua 4 kịch bản: (1) Baseline, (2) Cắt ngoại lai 1% đỉnh & lỗi lệch UTC > 60s, (3) Cửa sổ đối xứng $\pm 18$ tháng quanh mốc thu phí, và (4) Cohort 27 trạm cố định.

---

## Hồi 3: Từ Hiểu biết đến Hành động — Dự báo Vận hành ngay khi cắm sạc ($t = 0$)

### Q5 — Dự đoán phiên được ghi nhận là kết thúc bởi hệ thống (Thái — ML Classification)

* **Câu hỏi nghiên cứu:** Ngay khi một phiên sạc bắt đầu, **đội vận hành và giám sát trạm sạc Palo Alto** có thể dự đoán phiên nào nhiều khả năng được ghi nhận là kết thúc bởi hệ thống (`CPS Server` — chiếm 2,72% trong 259.411 phiên) để ưu tiên theo dõi và kiểm tra nguyên nhân hay không?
* **Tiêu chí ML thỏa mãn & Cách thực hiện:**
  * **User & Decision:** Phục vụ *Đội vận hành & giám sát trạm sạc* trong việc ưu tiên theo dõi các phiên có xác suất rủi ro cao và kiểm tra nhật ký vận hành (không tự suy diễn là lỗi thiết bị nếu chưa có bằng chứng độc lập).
  * **Định nghĩa nhãn & Chống Data Leakage:** Phân loại nhị phân `Ended By == CPS Server` (tách bỏ `Missing` và `Unknown`). Chỉ dùng thông tin có tại $t = 0$ (trạm, cổng, loại cổng, đặc trưng lịch giờ Palo Alto, bối cảnh ngày lễ từ Q2, và thống kê lịch sử của các phiên đã kết thúc trước thời điểm dự đoán). Loại bỏ toàn bộ cột kết thúc (`End Date`, `Transaction Date`), thời lượng (`Total Duration`, `Charging Time`, `idle_time_hours`), sản lượng (`Energy (kWh)`, `GHG/Gasoline Savings`, `Fee`, `avg_power_kw`).
  * **Chiến lược chia dữ liệu:** Sử dụng **Time-based split** (huấn luyện trên quá khứ, kiểm tra trên giai đoạn tương lai) và **Time-series Cross-Validation** trên tập Train; đánh giá riêng các trạm/cổng mới ít dữ liệu lịch sử.
  * **Pipeline & Đánh giá:** Đóng gói tiền xử lý trong `scikit-learn Pipeline`; so sánh ít nhất 2 mô hình phân loại với *Majority-class baseline*; đánh giá bằng **PR-AUC, Precision, Recall, F1** và Confusion Matrix cho lớp thiểu số; phân tích lỗi theo trạm/cổng/giai đoạn và giải thích đặc trưng bằng *Permutation Importance*.

### Q6 — Dự đoán sản lượng điện năng tiêu thụ của phiên sạc (Tân — ML Regression)

* **Câu hỏi nghiên cứu:** Dựa vào các thông tin biết trước ngay tại thời điểm xe vừa cắm cáp (thời điểm bắt đầu, vị trí trạm, loại cổng sạc, lịch sử thói quen người dùng), **đơn vị vận hành lưới điện và trạm sạc** có thể dự đoán chính xác sản lượng điện năng tiêu thụ (`Energy (kWh)`) của phiên sạc đó hay không?
* **Tiêu chí ML thỏa mãn & Cách thực hiện:**
  * **User & Decision:** Phục vụ *Đơn vị vận hành lưới điện (Smart Grid Load Management)* trong việc dự báo phụ tải cục bộ để điều phối công suất biến áp giờ cao điểm, đồng thời giúp người dùng ước tính chi phí nạp điện.
  * **Chống Data Leakage:** Chỉ dùng thông tin tại $t = 0$: đặc trưng thời gian chu kỳ ($\sin/\cos$ giờ và tháng, thứ, cuối tuần, bối cảnh ngày lễ từ Q2, giai đoạn thu phí `Is_Paid_Period` từ Q4), đặc trưng không gian/phần cứng (`Station_Label`, `Postal Code`, `Port Type`, tọa độ), và đặc trưng lịch sử (`User ID`, cụm trạm theo khung giờ tính trên tập Train). Loại bỏ biến đồng tuyến ($r = 1.00$) là `GHG Savings (kg)`, `Gasoline Savings (gallons)` cùng toàn bộ biến tương lai (`End Date`, `Total Duration`, `Charging Time`, `idle_time`, `avg_power_kw`, `Fee`, `Ended By`).
  * **Chiến lược chia dữ liệu:** Sử dụng **Time-based split** nghiêm ngặt (ví dụ: Train trước năm 2019, Test từ năm 2019 – đầu 2020).
  * **Pipeline & Đánh giá:** Đóng gói tiền xử lý trong `scikit-learn Pipeline`; so sánh 3 cấp độ mô hình (`DummyRegressor`/`Ridge` baseline, `RandomForestRegressor`, và Gradient Boosting `LightGBM`/`XGBoost`/`HistGradientBoostingRegressor`); đánh giá một lần trên tập Test bằng **MAE, RMSE và $R^2$**; phân tích sai số và mức đóng góp đặc trưng.

---

## Bảng tổng hợp mức độ phủ tiêu chí (CSC17104)

| Câu hỏi | Phụ trách | Loại | D1 | D2 | D3 | D4 | D5 | D6 | ML Pipeline |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Q1** | Thái | Non-ML | | ✅ | ✅ | ✅ | ✅ | ✅ | |
| **Q2** | Tuấn | Non-ML | ✅ | ✅ | | ✅ | ✅ | | |
| **Q3** | Tuấn | Non-ML | | | ✅ | ✅ | ✅ | ✅ | |
| **Q4** | Tân | Non-ML | | ✅ | | ✅ | ✅ | ✅ | |
| **Q5** | Thái | ML (Class.) | | | | | | | ✅ |
| **Q6** | Tân | ML (Reg.) | | | | | | | ✅ |