# Global feature ablation đã hoàn tất

02/11/2026. **Giữ active; không loại feature hoặc thay joint TA bằng abstract-only.**
Đã hoàn tất cả phần chính lẫn hai biến thể inference trước đây còn chờ. Báo cáo
[findings-vi.md](findings-vi.md) giữ nguyên trạng thái lúc phần chính vừa xong;
tài liệu này bổ sung kết quả cuối, không ghi lại artifact đã khóa.

## Kết quả trên đúng active/top65%

| Biến thể | Outer5 Score | ΔOuter | Historical21CV | Panel3batch |
|---|---:|---:|---:|---:|
| Active | **0.650782** | — | **0.652439** | **0.631974** |
| Bỏ abstract, TA dùng title-only cùng slot | 0.648108 | −0.002674 | 0.650123 | 0.629159 |
| TA dùng abstract-only, title vẫn có ở nhánh khác | 0.646160 | −0.004622 | 0.650323 | 0.630066 |
| Bỏ title toàn hệ, giữ metadata và abstract-only TA | 0.563017 | −0.087765 | 0.563170 | 0.556878 |

Abstract-only trong TA: ΔQ−0.003557064, ΔR−0.006469663;1/5outer tăng,
5/21CV tăng,0/3panel tăng. So active, đưa thêm11relevant nhưng mất20, loại6nhãn1
nhưng thêm15; bỏ sót26nhãn4–5 so với25active.

Bỏ title toàn hệ: ΔQ−0.081190154, ΔR−0.089861014; không batch nào tăng trong
cả29batch. Thêm97relevant nhưng mất222, loại69nhãn1 và thêm194; high missed85.
Đây là ablation input kèm bỏ các learner không còn feature, không phải phép đo
title giữ nguyên mọi cấu trúc model. Không diễn giải−0.087765 thành tỷ lệ đóng
góp độc lập/cộng được của title.

## Head riêng lẻ và phần bổ sung cho ensemble

| Ridge alpha.1, 768d/L2 | Outer Score | CV Score | Panel Score |
|---|---:|---:|---:|
| Title-only | **0.636056** | **0.639599** | **0.617443** |
| Joint title+abstract | 0.617705 | 0.619480 | 0.603836 |
| Abstract-only | 0.574543 | 0.576484 | 0.560351 |

Title-only head mạnh hơn joint khi đứng riêng; tuy vậy, **đổi joint thành
title-only trong slot TA làm ensemble giảm điểm**. Joint cung cấp tín hiệu bổ
sung trong graph đã có nhiều nhánh title. Các kết quả này tương thích, không
đồng nghĩa head mạnh nhất riêng lẻ sẽ là nhánh bổ sung tốt nhất. Không kiểm
chứng cơ chế cụ thể bằng các bảng này, và không tune blend theo chúng.

## Diễn giải giới hạn dữ liệu

Abstract-only encode1736bài có abstract. **445/2181bài thiếu abstract dùng zero
vector**, không title fallback, nên Ridge dự đoán intercept ở các hàng đó.
Joint/title-only vẫn có title ở các trường hợp này. Do đó so sánh phản ánh cả
representation lẫn mức sẵn có của dữ liệu; không chứng minh abstract intrinsically
kém hơn title hoặc một abstract encoder khác không thể hữu ích.

Input chỉ là SEP+abstract, không lấy title, tác giả, venue/year làm text encoder.
Bỏ title toàn hệ loại L/title lexical khỏi R, bỏ E/Cat/kNN, R còn metadata,
TA còn abstract-only với weight.2. Nội dung abstract tự nhắc lại title không
bị chỉnh sửa. Không thêm indicator mới, không loại các bài thiếu khỏi chấm điểm.

Tổng hợp với phần chính: lexical và dense representation đều hữu ích; abstract
có giá trị bổ sung ở active hiện tại; venue/year/số tác giả đóng góp nhỏ, không
ổn định trên mọi track. Giữ baseline, không tự mở thêm grid, không cần thêm lệnh
để hoàn tất ablation này.

## Kiểm chứng và chi phí

29abstract-only Ridge models đã replay native,29batch optional metrics tái tính
khớp. Oracle scalar riêng đối chiếu174full-batch và1320half results, gồm cả
3standalone heads. Bản chính và optional commits đều nguyên hash;945nguồn đầu
vào bảo toàn. Main verification trước đó319full-batch/2420half results giữ nguyên.

Encoder checkpoint title replay maxerror1.3113e-6; abstract-view replay1.9073e-6,
đều trong tolerance1e-4;2abstract bị truncate theo max512 đã đăng ký. Inference
chunk time192.825giây,29Ridge fit task time0.913giây; không phải tổng wall time
bao gồm environment/cache/verification. Không train encoder hoặc đọc nhãn
holdout/test. Không sửa active, không tạo hoặc nộp submission.

Development đã dùng nhiều lần, các kết luận là exploratory. Metric local khớp
Evaluation người dùng gửi; official scorer chưa xác minh độc lập, không dự báo
leaderboard. [Báo cáo optional](reports/abstract-only/report.md),
[per-batch.csv](reports/abstract-only/per-batch.csv),
[JSON gồm standalone và membership](reports/abstract-only/report.json),
[kiểm chứng](abstract-only-independent-verification.json),
[completion](final-completion-evidence.json).
