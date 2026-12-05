# Chất lượng abstract v5

## Kết quả sau lượt thu thập bổ sung

Hiện có **2419/3090 abstract (78,28%)**, gồm1976/2494 train và443/596 test. So với quality pass ban đầu2401 abstract, tăng18:13 train,5 test. So với v4, tăng18 bài mới và loại1 bài gán nhầm (test1032), tức tăng ròng17. Không mất abstract hợp lệ khác; các abstract đã có không bị đổi sang nguồn nội dung khác.

17 bài bổ sung lấy từ Crossref bằng tìm theo tiêu đề + tác giả;1 bài từ metadata abstract trên trang toàn văn công khai (test2808). Train1348 khớp tiêu đề và toàn bộ6 tác giả, nhưng DOI nguồn khác DOI metadata gốc và năm lệch1; giữ flag review, chưa coi là lỗi chắc chắn hoặc tự sửa metadata gốc.

Lượt này đã hoàn tất689 author searches và672 paper recoveries. Còn671 bài:335 access_blocked,281 no_source_url,28 metadata_only,17 identity_review,9 fulltext_no_extractable_abstract,1 retryable_error. Không còn nhóm search chưa chạy trong lượt đã đăng ký; lặp lệnh với cache hiện tại không bảo đảm có thêm dữ liệu.

Sau làm sạch working collection có545 abstract thay đổi định dạng và218 bài cần review. Bài1032 không còn được collector chọn, vì vậy action quarantine không xuất hiện trong thống kê working collection mới; candidate gán nhầm vẫn lưu trong evidence gốc/v4 và bị loại khỏi dữ liệu dùng được.

Đã xác minh output/source hashes,948 evidence file,định danh candidate của2419 abstract,join2494/596 paper và tính tương thích loader;9 unit test đạt. V4 giữ nguyên toàn bộ output hash. Không train hoặc sinh submission mới. Bằng chứng: `artifacts/abstracts-v5/post-harvest-verification.json`; danh sách18 bài mới: `harvest-gains.csv`. Đã sửa recovery queue dùng trạng thái working collection thay vì đọc trạng thái v4 cũ.

Đã tạo bộ nghiên cứu mới tại `artifacts/abstracts-v5/`, giữ nguyên toàn bộ output v4 đã dùng trong các thí nghiệm trước. Chưa train model hoặc đo điểm Kaggle trên v5.

## Kết quả quality pass ban đầu, trước thu thập mới

| Mục | Kết quả |
|---|---:|
| Tổng paper | 3090 |
| Abstract v4 | 2402 |
| Abstract dùng được sau quality pass | 2401 |
| Train có abstract | 1963/2494 |
| Test có abstract | 438/596 |
| Abstract thay đổi nội dung do làm sạch | 539 |
| Abstract cách ly vì sai định danh | 1 |
| Bài cần review | 217 |
| Paper còn thiếu nội dung dùng được | 689 |

**Test ID1032, “Introduction.”** được v4 gán abstract từ HAL `hal-04591516v1`, tác giả Anne Favier/Christine Buignet/Carole Nosella; metadata bài đích ghi Elena Faur/Ciprian Speranza và DOI `10.55245/energeia.2025.01`. Candidate được chọn chỉ trùng tiêu đề chung và năm, không có DOI/tác giả corroboration. V5 cách ly nội dung đó, giữ nguyên raw abstract, URL, candidate key và response hash trong provenance để kiểm tra. V5 chưa có abstract đúng cho bài này; không lấy một bài “Introduction” khác để lấp chỗ trống.

## Chính sách chất lượng

- Với tiêu đề chung như Introduction/Preface/Editorial, phải có DOI hoặc tác giả khớp hoặc bằng chứng mục lục + front matter; trùng tiêu đề/năm chưa đủ. Candidate PDF superseded không được chấp nhận lại.
- Với tiêu đề đặc trưng, tác giả/DOI xung đột được flag review, không tự động loại bỏ vì metadata gốc cũng có thể sai. Không dùng Label hoặc feedback leaderboard cho đối chiếu/làm sạch.
- Bỏ nhãn Abstract dư khi xác định được đó là nhãn, giữ cụm chuyên môn “Abstract interpretation”. Dùng NFC và mở rộng ligature PDF, giữ superscript/toán tử; không dùng NFKC trên abstract.
- Tách Keywords/Index Terms dạng đuôi metadata rõ ràng. Chỉ nối `pro- gramming` thành `programming` khi dạng nối xuất hiện trong ít nhất3 abstract khác nhau của corpus không nhãn. Không tự nối mọi dấu gạch ngang; compound và trường hợp chưa rõ được giữ để review.
- Abstract ngắn vẫn giữ nếu có bằng chứng đúng bài; độ dài không đủ để kết luận là sai. Không sinh lại hoặc paraphrase abstract.

Có341 trường hợp bỏ prefix Abstract,143 trường hợp sửa Unicode/entity,180 trường hợp nối từ có bằng chứng corpus,2 trường hợp bỏ đuôi Keywords. Một bài có thể có nhiều thay đổi. Các flags review gồm121 xung đột tác giả,4 xung đột DOI,83 còn gạch nối PDF,13 abstract ngắn,1 abstract dài và1 tiêu đề chung không corroboration; các nhóm có giao nhau.

`raw_abstract` giữ nội dung đầu vào, `raw_abstract_sha256` và `abstract_sha256` cho phép kiểm tra trước/sau. `changes.csv` lưu thay đổi, `quality-review.csv` là danh sách cần kiểm tra. `provenance.json` nối từng bản ghi tới candidate/URL/response hash; `evidence.json` ghi SHA của file cache/PDF/text/style được chọn. Hash extraction text cũ dùng UTF8 sau universal-newline decoding; evidence inventory mới ghi exact file bytes, phân biệt CRLF.

## Thu thập bổ sung

Các đường dẫn và lệnh ở phần này ghi lại thao tác trong repo nghiên cứu. Bản nộp dùng embedding trong `active-inputs/` theo [README](../README.md).

Missing queue ban đầu:303 access_blocked,301 no_source_url,57 metadata_only,18 identity_review,10 fulltext_no_extractable_abstract. Các trạng thái này thừa kế bằng chứng v4; trạng thái sau thu thập nằm ở phần kết quả mới đầu báo cáo.

Lệnh chạy lâu để người dùng tự chạy:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File D:\Code\261\DataMining\src\scripts\run_abstract_quality.ps1 -Stage harvest -Limit 80
```

Lần đầu tạo working collection riêng `artifacts/abstracts-v5-harvest/`, sao chép khoảng366MB HTTP/PDF cache và candidate evidence từ v4. Giữ thông tin nguồn bị chặn, không thay TLS hay vượt access challenge. Lượt mới thử truy vấn Crossref theo title + first author (5 kết quả), sau đó tìm nguồn HTML/PDF công khai bằng harvester hiện có và áp matcher mới. Stage này có mạng; dependency lấy qua uv cache theo pin cũ, không sửa model lock.

Truy vấn mới dùng `query.bibliographic` kết hợp `query.author`, theo [tài liệu Crossref](https://github.com/CrossRef/rest-api-doc#field-queries), tránh trường `query.title` đã ngừng hỗ trợ.

Limit80 áp cho mỗi lượt author-search và paper recovery, không giới hạn việc duyệt các mục lục hội nghị. Có heartbeat30s và progress từng paper. Chạy lại cùng lệnh để sang nhóm chưa xử lý nhờ `author-search-done.json` và `paper-recovery-done.json`; HTTP cache vẫn được giữ. `-Limit 0` xử lý toàn bộ nhóm còn lại và có thể chạy lâu. Lượt này không bật browser/OCR.

Ctrl+C để dừng; đợi process thoát trước khi tắt máy. Candidate/HTTP/queue được lưu; nhóm fulltext bị gián đoạn có thể chạy lại từ cache. Sau mỗi lượt hoàn tất, quality pass xuất lại v5 và cập nhật thống kê, không chạm v4. Không bảo đảm lấy thêm nội dung ở nguồn đã chặn hoặc bài vốn không có abstract.

## Kiểm tra và sử dụng

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File D:\Code\261\DataMining\src\scripts\run_abstract_quality.ps1 -Stage quality
```

Quality pass không truy cập mạng; dùng working collection nếu đã tồn tại, nếu chưa dùng v4. Unit tests ở `tests/unit/test_abstract_quality_v5.py`. Kiểm tra bộ dữ liệu thật xác nhận3090 khóa duy nhất,metadata đúng bản gốc,output hashes,không Label,cách ly đúng test1032 và đọc được bằng loader train/test hiện có. Bằng chứng `post-build-verification.json`. Các model/embedding cũ chưa chuyển sang v5; sau khi chốt dữ liệu cần tạo embedding và ablation riêng mới biết làm sạch có tăng score hay không.
