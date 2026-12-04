# Đối chiếu Evaluation nguyên văn người dùng cung cấp — 02/11/2026

**Evaluator local khớp phần Evaluation chi tiết vừa được cung cấp.** Đây là đối chiếu code với văn bản người dùng gửi, không phải kiểm chứng độc lập mã scorer Kaggle. Bản nguyên văn được giữ byte-for-byte tại [source.txt](../artifacts/evaluation-evidence-2026-11-02/source.txt), gồm cả Overview mâu thuẫn với Evaluation. Không sửa hồ sơ audit cũ đã khóa hash; tài liệu này bổ sung trạng thái mới.

| Nội dung Evaluation | Code local `paper_priority/metric.py` | Kết luận |
|---|---|---|
| Priority hữu hạn, không âm; 0 bỏ chọn, dương được chọn | Kiểm tra finite/nonnegative; lọc `p > 0` | Khớp |
| Priority giảm dần; tie bằng ID tăng theo text | `key=(-p[i], ids[i])`, ID là string | Khớp |
| Không chuyển priority sang rating; không có shortlist cố định | Dùng priority để chọn và sort, không làm gain | Khớp; top65% là chính sách model, không phải cutoff evaluator |
| Gain `(y−1)/4`, weight `1/log2(r+1)` | Cùng công thức, r bắt đầu từ 1 | Khớp |
| Q là weighted mean gain, không chuẩn hóa theo ideal ranking | Chia cho tổng weight của danh sách được chọn | Khớp |
| R = selected Label>1 / toàn bộ Label>1 trong split | Denominator giữ cả relevant có priority 0 | Khớp |
| `Score=2QR/(Q+R)`; component 0 thì Score 0 | Cùng công thức và quy ước | Khớp |
| Empty list Q=0; không relevant thì R=0 | Cùng quy ước | Khớp |
| Public/Private mỗi bên 298, tính độc lập | Hàm metric tính trên IDs được truyền vào | Hợp đồng khớp; không biết membership hidden nên không tái lập split thật |
| Coverage không dùng title similarity | Không dùng title/embedding trong metric | Khớp |

Ví dụ Q=.8, R=.6 cho Score=.6857142857. Priority 0 có nghĩa bỏ chọn, không phải một nhóm đồng hạng được đọc cuối. Relevance đánh giá cả membership và order; coverage là recall của bài đáng đọc, không phải độ đa dạng chủ đề. Đa dạng hóa bằng MMR/clustering không được cộng điểm trực tiếp theo Evaluation này.

## Mâu thuẫn nguồn và mức xác nhận

Overview ghi 60% normalized relevance +40% normalized coverage theo title similarity; Evaluation chi tiết ghi harmonic mean, rating-based recall và nói rõ title similarity không thuộc metric. Dùng Evaluation chi tiết làm hợp đồng hiện tại, giữ nguyên mâu thuẫn thay vì trộn hai công thức. Nếu ban tổ chức xác nhận scorer khác, cần version evaluator và replay development trước khi tune lại.

Trọng số **60% leaderboard ranking grade +40% report grade** là công thức điểm môn học riêng; ranking grade dựa trên thứ hạng Private và các band ở Rules, không phải raw Score nhân 10. Bản gửi chưa gồm đầy đủ Rules hoặc rubric chấm nhãn/reading preferences. Không suy ra quyền dùng nguồn dữ liệu ngoài từ câu cho phép additional techniques.

## Tác động tới các kết luận nghiên cứu

- Đã đáp ứng phần **đối chiếu công thức với Evaluation nguyên văn người dùng cung cấp** vốn còn thiếu ở oracle audit. Những ghi chú cũ “chưa có nguyên văn” là trạng thái tại thời điểm lập báo cáo; không viết lại artifact đã khóa. Chưa có official scorer code hoặc xác minh web độc lập.
- Không cần đổi công thức hoặc chạy lại training. Replay baseline 29 batch và semantic fixtures vẫn khớp; evidence ở [verification.json](../artifacts/evaluation-evidence-2026-11-02/verification.json).
- Kết luận giữ active top65%, binary relevance không cải thiện và oracle chỉ đo dư địa không thay đổi. Không suy ra Public/Private score từ development.
- Văn bản xác nhận Label là **reading preference**, không chỉ topical relevance hoặc chất lượng khoa học. Chưa mô tả cụ thể người đọc ưu tiên lĩnh vực, loại đóng góp hoặc ứng dụng nào; vì vậy không giải thích được tự động nhãn 1/4 của cặp 1062–1153.
- “No additional labeling is required” nghĩa không cần gán nhãn mới để hoàn thành bài tập. Đề xuất hỏi tiêu chí/reading context trong content audit là làm rõ nhãn có sẵn, không phải yêu cầu thêm nhãn hay sửa nhãn. Không có căn cứ kết luận nhãn sai.
- Chưa có tín hiệu nội dung đủ nhất quán để đăng ký train tiếp. Giữ baseline; nếu bổ sung abstract hoặc ngữ cảnh, phải xác nhận Rules phù hợp và đăng ký phép thử riêng trước khi đánh giá.

Không train, không đọc nhãn holdout/test, không thay active hoặc submission trong lượt đối chiếu này.
