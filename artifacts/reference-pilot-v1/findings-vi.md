# References pilot: chưa đạt gate mở rộng

15/11/2026. **Đóng pilot này, chưa mở rộng collection hoặc chạy ranking.**
Đã truy vấn đủ30 bài thuộc mẫu cố định;29HTTP200, mộtHTTP504 ở1148 giữ nguyên
không retry. Đọc kiểm tra xác minh23định danh;22bài trong số đó có outgoing
references trả về. Thiếu một định danh so với gate đã khóa24/30.

| Điều kiện mở rộng | Quan sát | Kết luận |
|---|---:|---|
| Định danh xác minh>=24/30 | 23/30 (76.7%) | Không đạt |
| Định danh xác minh có references không rỗng>=18/30 | 22/30 (73.3%) | Đạt ở mức work-linked list |
| Không có wrong-paper join được xác nhận còn đưa vào tập chấp nhận | 0ca phát hiện trong23bài đã chấp nhận | Không thay thế kiểm tra phiên bản |
| Toàn gate | — | **Không đạt; không mở rộng** |

References trên là các OpenAlex work IDs được gắn với tác phẩm đã đối chiếu,
không phải toàn bộ bibliography được kiểm chứng từng mục với PDF hoặc đúng
publication version. Chưa khẳng định danh sách gộp preprint/publisher giống
references của bản conference. Ngay cả diễn giải gate dễ hơn ở mức work-linked
list thì điều kiện định danh vẫn không đạt. Không nới ngưỡng sau khi xem kết quả.

## Độ phủ theo venue gốc

| Venue | Mẫu | Định danh xác minh | Có references không rỗng |
|---|---:|---:|---:|
| CAV |6|5|5|
| ICLP |6|3|3|
| KR |6|4|3|
| LICS |6|6|6|
| LPNMR |6|5|5|
| Tổng |30|23|22|

Mẫu sáu bài mỗi venue theo hash, không phải tỷ lệ venue toàn development.
Độ phủ khác nhau không chứng minh venue nào đem lại tín hiệu preference tốt.
Theo năm gốc: [year-coverage.csv](year-coverage.csv); không đổi năm theo kết quả.

## Các trường hợp cần giữ lại

- **79:** title/authors gần khớp nhưng DOI10.29007/c25r là LPAR2024; metadata
  ghi ICLP2025. Bản ICLP2025 xuất bản EPTCS2026 nói rõ là updated version của
  bản LPAR. Không tự chọn một publication để vượt gate, không thay DOI/input.
  [LPAR record](https://floc-conference.org/publications/paper/n9Jl),
  [ICLP updated version](https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?ICLP2025.32.pdf=).
- **1911:** publisher xác nhận Kristijan Rupić, Lovro Rožić, Ante Derek tại
  FMBC2020, trong khi input ghi Bartoletti/Zunino và venuecav. Đây là xung đột
  metadata nguồn, chưa tự sửa hoặc chấp nhận join dựa trên title.
  [Dagstuhl](https://drops.dagstuhl.de/entities/document/10.4230/OASIcs.FMBC.2020.7).
- **210/1269:** record proceedings volume, không xác minh được reference list
  cho một paper theo quy tắc pilot.1269trả về cả tập proceedings không có tác
  giả trong input; không lấy type conference-paper làm đủ bằng chứng.
- **171/644:** không có candidate đúng title trong ba kết quả giới hạn. Không
  kết luận OpenAlex không có paper đó; không mở thêm search/fallback.
- **1148:** HTTP504, references unknown; không biến thành zero.

Đối với **1558**, publisher xác nhận bảnCAV2024; chọn candidateconference DOI
10.1007/978-3-031-65633-0_13, không union với candidatearXiv riêng. **1325** chọn
LPNMR2022 đã được thư mục tác giả xác nhận, bỏ candidateTPLP2024 cùng title.
[CAV](https://link.springer.com/chapter/10.1007/978-3-031-65633-0_13),
[IASCAR conference](https://iccl.inf.tu-dresden.de/web/Inproceedings3335).

**85/147** có năm sự kiện khác năm xuất bảnEPTCS; author-deposited records
liên kết đúng target DOI và ghi rõICLP2025/EPTCS2026, ICLP2024/EPTCS2025.
Giữ khác biệt này trong review; không gọi mọi lệch một năm là wrong paper.
[85](https://arxiv.org/abs/2601.04273), [147](https://arxiv.org/abs/2502.09236).

## Kết nối chỉ trong training fold tương ứng

Với23query có định danh chấp nhận, tìm chỉ trong các paper thuộc mẫu đã xác minh
và nằm trong đúng training fold. Không tìm ở evaluation cùng fold; loại cùng
duplicate group. Không đọc Label hoặc prediction.

| Fold | Bài pilot evaluation | Query xác minh | Có ít nhất1train neighbour chung reference |
|---|---:|---:|---:|
|outer-0|8|5|2|
|outer-1|7|7|4|
|outer-2|1|1|0|
|outer-3|9|6|4|
|outer-4|5|4|1|
|Tổng|30|23|11|

Có11/23query chia sẻ ít nhất một reference với phần training nhỏ đã thu thập;
không thấy query-cites-train edge trực tiếp trong phần này. Đây **không phải độ
phủ full training fold**, không phải phép đo preference và không chứng minh
reference features có ích. Các training paper chưa thu thập có trạng thái unknown.
ID619 có0references được provider trả về; không suy ra paper không có bibliography.
Chi tiết pair/IDs: [fold-connections.json](fold-connections.json).

## Kiểm chứng, chi phí và giới hạn

Original17 và recovery13 packets khớp hashes,URL/candidate replay; IDs disjoint,
đúng30sample, không retry1148 hoặc đổi query. Original source/registration và
thresholds bảo toàn. Sửa type conference-paper chỉ là compatibility amendment;
raw output và whitelist assessment cũ vẫn giữ nguyên.

Đối chiếu13định danh với publisher-deposited Crossref evidence đã lưu từ audit
identity, kiểm hash wrapper/body và exact DOI/title. Những bài còn lại có ghi
nguồn primary/author/institutional được đọc qua web trong manual-review.json;
không tuyên bố đã lưu raw HTTP của các trang đọc bằng web hoặc đọc toàn PDF.
Đây là cùng assistant review, không annotation độc lập. Danh sách reference
match bằng metadata có thể thiếu hoặc sai; OpenAlex nêu rõ giới hạn này trong
[tài liệu citations](https://help.openalex.org/data/works/citations/).

Tám unit tests:4collector,2recovery,2scope/connection. Reviewer replay metadata,
source hashes,summary counters,fold membership vàduplicate guards; không fit.
Tổng thời gian request do collector ghi32.091giây, chưa gồm web/manual review,
pytest hoặc thời gian giữa hai lượt chạy; không gọi là tổng thời gian nghiên cứu.

**Không còn lệnh chờ của pilot.** Không train, tune, download encoder, đọc nhãn
holdout/test, thay active hoặc xuất submission. Active vẫn outer0.650781709291.
Kết quả này chưa bác bỏ mọi cách dùng references; chỉ chưa đáp ứng gate của nguồn,
quy tắc lookup/identity và mẫu đã khóa. Không tự mở thử nguồn/query/rule khác để
cứu gate. Nếu nghiên cứu lại cần một giả thuyết và pilot mới, tách khỏi kết quả này.

[Manual review](manual-review.json), [summary](review-summary.json),
[completion](completion-evidence.json), [thiết kế](../../../docs/reference-pilot.md).
