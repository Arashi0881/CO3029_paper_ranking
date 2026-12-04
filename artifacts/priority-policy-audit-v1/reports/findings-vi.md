# Kết luận audit priority

**Giữ active top65%.** Trong evaluator local hiện hành,không có cải thiện từ
đổi thứ tự dòng zero hoặc đổi cách mã hóa priority giữ nguyên ranking. Chọn
toàn bộ bài làm điểm giảm mạnh. Không tạo hoặc đổi submission.

## Phạm vi xác nhận

Evaluator là bản tự triển khai dựa trên nội dung Evaluation người dùng đã cung
cấp,chưa có mã scorer chính thức được xác minh. Các kết luận dưới đây là local,
không tự xác nhận hành vi Public/Private leaderboard. Overview mâu thuẫn với
Evaluation vẫn được lưu trong provenance.

Code lọc priority>0 rồi sort priority giảm,ID chuỗi tăng. Zero bỏ chọn và không
chiếm vị trí. Negative/nonfinite bị từ chối. Priority không được dùng trực tiếp
như predicted rating hoặc hệ số gain. Q là weighted gain (Label−1)/4 với trọng
số1/log2(rank+1),R là recall Label>1,Score là harmonic mean Q/R.

## Baseline và các chính sách

| Track | A: top65% | B: chọn tất cả | C: tất cả,không tie | Delta B−A |
|---|---:|---:|---:|---:|
| Outer5fold | 0.650781709291 | 0.594578600700 | 0.594578600700 | −0.056203108591 |
| Historical21CV | 0.652439441199 | 0.599377900981 | 0.599377900981 | −0.053061540218 |
| Panel3batch | 0.631974338070 | 0.584212932508 | 0.584212932508 | −0.047761405562 |

Baseline replay pass đủ29batch,bao gồm priority hashes,mask/order và Q/R/Score
đầy đủ;không chỉ khớp mean. B/C có cùng tổng thứ tự score giảm,ID chuỗi tăng,
nên bỏ tie bằng priority phân biệt không đổi kết quả ở đây.

Outer A→B:Q0.540609754029→0.423063964750;R0.817410587659→1.000000000000.
Coverage tăng nhưng relevance giảm nhiều hơn,do danh sách mở rộng;không quy
chênh lệch−0.056203cho tie hoặc độ lớn priority đơn thuần.

Năm D-row (ID tăng/giảm,seeds261/262/263) giữ zero đều khớp A trong tolerance.
Mọi1131global row shuffles giữ cặp ID/priority không đổi đều giữ metrics.
Do đó không có bằng chứng local cho lợi ích đổi thứ tự dòng file.

Năm D-tail giữ head nhưng gán priority dương cho tail đều chọn toàn bộ bài.
Ví dụ outer D-tail ID tăng/giảm đạt0.594301446182/0.594380510255,thấp hơn A
0.056480263109/0.056401199036. Khác biệt giữa các tail orders nhỏ hơn tác động
mở rộng tập chọn. D-tail vs A không là phép thử thứ tự thuần vì membership đổi.

## Cảnh báo số học: không gọi là invariance pass

Trong377controls2p+1,có10ca float64 làm nhập các score rất gần nhau thành tie.
Trong10ca đó,8ca giữ metrics,2ca đổi Q/Score rất nhỏ do tie
breaker thay đổi thứ tự. Các ca này được lưu pass=false,diagnostic.resolved=true
với ID/giá trị trước–sau;không bị xóa hoặc đổi công thức để làm pass.

Hai ca đổi metrics:panel1ΔScore+0.000000237522,panel2+0.000000402522.
Đây không là bằng chứng evaluator dùng magnitude trực tiếp:phép biến đổi không
còn tăng nghiêm ngặt trên các giá trị float64 đã biểu diễn. Xem collisions trong
report.json và reports/invariance.csv. Không tune theo các sai khác này.

Lượt kiểm tra đầu bị chặn và bản trước chuẩn hóa hiển thị CSV được giữ riêng
ở hai thư mục archive cạnh study. Generator13policy,catalog,seeds không đổi;
thay đổi chỉ bổ sung chẩn đoán collision và định dạng delta. Priority outputs
của lượt trước được đối chiếu giữ nguyên trong completion evidence.

## Evidence và bước tiếp theo

34tests;29baseline batches;377policy results;1131row shuffles;377encoding
controls;180source/code hashes bảo toàn. Oracle độc lập và replay toàn bộ
metrics/commits đều đạt. Half summaries tách100nested/120panel halves,không
recutoff subset hoặc pooling prediction giữa folds. Zero train/tune/inference,
zero nhãn holdout/test được đọc;không thay active/submission.

Kết quả ủng hộ chuyển trọng tâm sang chất lượng prediction thay vì tìm lợi ích
từ thứ tự dòng zero hoặc đổi thang priority. Không kết luận mọi chính sách
cutoff đều tối ưu:menu này chỉ đối chiếu top65% với full list và tail controls.

Chi tiết đầy đủ:[report.md](report.md),report.json,batch-metrics.csv;
proof:../final-verification.json. Kết quả development không dự báo điểm Public.
