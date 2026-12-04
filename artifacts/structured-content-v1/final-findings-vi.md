# Structured content 2×2: giữ active

03/11/2026. **Đã hoàn tất80fit và replay. Thông tin trích bằng bộ rules hiện tại
không cải thiện trung bình outer với cả hai learner. Không thay active hoặc
submission, không mở rộng grid theo các outer diagnostics này.**

## So sánh đúng từng learner

| Learner | Feature nền Score | +Task/formalism/method Score | ΔScore | Fold tăng |
|---|---:|---:|---:|---:|
| Ridge | 0.641590 | 0.639711 | **−0.001879** |1/5|
| Logistic5class | 0.639761 | 0.636389 | **−0.003372** |2/5|

Cả hai learner đều giảm Q và R khi bổ sung trích:

| Learner | ΔQ | ΔR |
|---|---:|---:|
| Ridge | −0.001315 | −0.002873 |
| Logistic | −0.001811 | −0.006475 |

Interaction mô tả `ΔLogistic−ΔRidge` = **−0.001492972** về Score. Không thấy một
learner cứu được hiệu quả trung bình của representation mới trong menu này.
Đây không phải kiểm định ý nghĩa thống kê hoặc kết luận causal/cho mọi learner.

| Fold | ΔScore Ridge | ΔScore Logistic | Inner winner |
|---|---:|---:|---|
|outer-0|−0.001369|−0.014238|plus_ridge|
|outer-1|−0.003622|+0.005754|base_logistic|
|outer-2|−0.003157|+0.003685|base_logistic|
|outer-3|−0.008858|−0.011648|plus_ridge|
|outer-4|+0.007609|−0.000414|base_logistic|

Quy trình chọn4cell bằng3inner folds đạt outer **0.633569**, thấp hơn active
**0.650782** khoảng **0.017212**. Không được chọn lại base_ridge vì nhìn bảng
outer thấy cao nhất. Feature nền là pool chung các nhóm feature hiện có, không
phải graph ensemble active; active là reference riêng. So plus−base trong mỗi
learner mới trả lời tác dụng representation mới. Không suy mức giảm so active
hoàn toàn do extraction vì base cells cũng khác kiến trúc active.

## Giới hạn quan trọng: coverage ngoài pilot rất thấp

| Trường | Pilot40 bài có abstract | Full2181development | Coverage full |
|---|---:|---:|---:|
| task |22/40|184/2181|8.4%|
| formalism |25/40|493/2181|22.6%|
| method |18/40|41/2181|1.9%|

Schema/rules khóa sau đọc40bài trước prediction. Mọi giá trị có exact evidence,
không nhận Label/prediction/selected status, không có result field. Những điều
này không bảo đảm semantic correctness hoặc recall trên phần còn lại của corpus.
Pilot được dùng sửa dictionary/rules nên coverage trong pilot lạc quan; không
phải held-out chất lượng extraction. Full corpus có445bài thiếu abstract, nhưng
đó chưa đủ để quy toàn bộ chênh lệch coverage cho missingness. Method chỉ xuất
hiện41bài,18bài trong đó nằm ngay pilot: quy tắc còn rất hẹp theo mẫu đã xem.

Do đó kết quả chỉ hỗ trợ: **bộ trích conservative và TF-IDF serialization đã
đăng ký không giúp hai learner ở phép thử này**. Chưa đủ bằng chứng nói rằng
task/formalism/method không có thông tin hoặc mọi cách trích nội dung đều vô ích.
Cũng chưa chứng minh coverage thấp là nguyên nhân chính làm Score giảm; không
có ablation trực tiếp nguyên nhân đó trong run này.

Nếu quay lại hướng này, bước cần trước train là kiểm tra chất lượng trên một
mẫu nội dung mới không dùng sửa rules, nhất là attribution và coverage ngoài
pilot. Giữ run hiện tại nguyên vẹn, không sửa ontology theo nhãn/outer score
hoặc tiếp tục mở grid learner/weight để tìm một hàng dương.

## Kiểm chứng và phạm vi

80native prediction replays,5inner selections và5outer packets tái tính khớp;
scalar oracle độc lập đối chiếu25full-batch metrics và500half metrics.29baseline
batches replay,204registered input hashes và schema/experiment commits bảo toàn.
4implementation tests trước run vẫn là source đã khóa. Không fit mới khi verify.

Chi phí80fit178.331giây task time, không phải wall time toàn bộ môi trường/IO;
không encoder training hoặc API cost. Không đọc nhãn holdout/test, không chạy
historical/full-dev refit. Development đã dùng nhiều lần; pilot text nằm trong
development: exploratory, không phải validation độc lập. Metric local khớp
Evaluation được cung cấp, official scorer chưa xác minh, không dự báo leaderboard.

Không còn lệnh đang chờ cho thí nghiệm này. [Report gốc](reports/report.md),
[Q/R/Score từng fold](per-fold.csv), [JSON](reports/report.json),
[verification](independent-verification.json), [completion](completion-evidence.json).
Pilot/nguồn/schema: [báo cáo chuẩn bị](report-vi.md),
[review từng bài](pilot/review-findings-vi.md), [schema](schema.json).
