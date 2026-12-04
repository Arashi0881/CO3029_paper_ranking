# Constrained decoding: đúng schema, chưa đạt chất lượng nội dung

15/11/2026. **Đóng diagnostic này; chưa mở validation hoặc ranking.** Ép schema
đã giải quyết lỗi cấu trúc, nhưng chưa giải quyết được chọn evidence và phân biệt
phương pháp hiện tại với tiền đề/tiêu chí thiết kế. Active giữ nguyên.

| Kiểm tra | Kết quả |
|---|---:|
| JSON và schema hợp lệ | 3/3 bài (V2: 0/3 schema) |
| Claim có evidence được host gắn đúng offset | 15/15 |
| Claim đạt đọc kiểm tra nghiêm ngặt về nội dung, vai trò và đoạn được dẫn | 5/15 |
| Bài có toàn bộ claim đạt đọc kiểm tra | 0/3 |
| Chạm giới hạn 2048 output tokens | 0/3 |
| Inference / tải model, Tesla T4 | 72.046 / 79.663 giây |

5/15 là kết quả đọc định tính của cùng assistant trên ba bài calibration đã biết,
không phải precision độc lập hoặc ước lượng tổng quát hóa. Offset đúng chỉ chứng
minh đoạn văn tồn tại; không chứng minh đoạn đó hỗ trợ claim.

## Lỗi cụ thể và phần được trích đúng

**Relational Machine Calculus (calibration-1):** task đúng ở mức toàn bài nhưng
dẫn b000–b001 là nền tảng chung; câu nêu đóng góp nằm ở b002. Formalism dẫn b011
mô tả first-order lambda/FMC tiền đề, chưa chứng minh RMC được nêu trong claim.
Claim kết hợp duality/unification/non-determinism lại dẫn các tiêu chí b003–b004
và gán adopted_component. Claim confluence dẫn b008 nói về duality. Các tiêu chí
mong muốn hoặc tính chất cần chứng minh cũng bị đưa vào method như thao tác cụ thể.

**Mass Spectrum Analysis with ASP (calibration-2):** task, tree representation
lấy cảm hứng từ SMILES và dùng ASP có hỗ trợ phù hợp. Nhưng method về grounding
dẫn b014–b015 chỉ định nghĩa graph/tree. Claim “search … in Rust” sai với chính
b007: phần triển khai Rust/web/API được phân biệt với tìm kiếm bằng ASP/clingo.
Đây là lỗi đọc quan hệ giữa các thành phần, không phải thiếu evidence nguồn.

**Vicious Circle Principle (calibration-3):** formalism ASP/aggregate/set ở mức
rộng và method định nghĩa answer set qua set reduct được hỗ trợ. Hai method còn
lại dẫn b000–b001 về Alog tiền nhiệm và ví dụ, rồi mô tả restriction như đóng góp
mới hoặc thay cơ chế bằng mục tiêu “intuitive meaning”. b008 nêu rõ phần mở rộng
Alog và alternative VCP/Slog+ của lượt hiện tại nhưng không được khai thác. Task
quá rộng, không giữ được phân biệt này. Không kết luận toàn bộ semantic Alog là
sai; vấn đề là evidence/vai trò và mức độ cụ thể của phần trích.

Chi tiết cả 15 claim, evidence nguyên văn và lý do từng quyết định:
[semantic-reading-pack.md](semantic-reading-pack.md),
[semantic-review.json](semantic-review.json).

## Kiểm chứng và giới hạn

ZIP trả về đúng whitelist 7 file; completion hashes, manifest/recipe, model
revision, runtime/checkpoint links và schema từng bài khớp. Replay host validator
cho cả ba output giữ nguyên fields và evidence offsets. Registered source hashes,
ZIP input và reserved-validation hash bảo toàn. Không sửa raw output hoặc nối
thêm evidence để làm pass. Không inference lại GPU hoặc rehash weight bytes tại
máy local; checkpoint file hashes là receipt do notebook trả về.

Model Qwen2.5-3B-Instruct revision
`aa8e72537993ba99e69dfaafa59ed015b17504d1`, LM Format Enforcer 0.11.3.
Prompt, ba input, window và ngân sách giữ nguyên V2; can thiệp là lọc token theo
schema. Việc sửa schema không đảm bảo semantics; phép thử chỉ có một run cho mỗi
recipe nên không ước lượng biến động runtime hoặc causal effect lên nội dung.

## Quyết định

Chưa đạt điều kiện chất lượng để mở tám bài validation đã giữ riêng hoặc đưa
feature trích vào ranking. Theo thiết kế đã khóa, đóng diagnostic, không mở grid
prompt/model/decoding tiếp. Một phần thông tin có sẵn trong window nhưng bộ trích
chưa gắn đúng claim–evidence–vai trò; chưa có bằng chứng feature này tăng Score.
Không kết luận mọi model mở hoặc constrained decoding đều vô ích.

Không đọc Label/holdout/test, không fit model, không thay active/submission.
Không có lệnh train/inference đang chờ của lượt này.

[Replay kỹ thuật](calibration-review.json),
[completion](completion-evidence.json),
[thiết kế](../../../docs/body-semantic-constrained.md).
