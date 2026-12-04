# Báo cáo thu thập abstract v4

Ngày hoàn tất kiểm tra: **21/10/2026**. Dữ liệu được lưu tại
[`artifacts/abstracts-v4/`](../artifacts/abstracts-v4/), có abstract cho
**2.402/3.090 bài (77,73%)**, tăng **265 bài** so với v3. Đây là bộ dữ liệu
nghiên cứu; chưa đưa vào huấn luyện hoặc submission. Quy định của cuộc thi về
external data vẫn chưa được xác minh.

Cập nhật sau báo cáo thu thập: người dùng đã yêu cầu huấn luyện với abstract.
Thí nghiệm nghiên cứu riêng đã hoàn tất; xem [kết quả huấn luyện](abstract-training.md).
Các phát biểu chưa dùng huấn luyện trong manifest/STATUS của collection là
snapshot tại thời điểm hoàn tất thu thập, trước yêu cầu huấn luyện này.

## Kết quả

| Tập | Tổng bài | v3 có abstract | v4 có abstract | Tăng | Còn thiếu |
|---|---:|---:|---:|---:|---:|
| Train | 2.494 | 1.770 | 1.963 | 193 | 531 |
| Test | 596 | 367 | 439 | 72 | 157 |
| Tổng | 3.090 | 2.137 | 2.402 | 265 | 688 |

Không mất abstract nào đã có ở v3. Trong 265 bài bổ sung, **145** lấy từ PDF
toàn văn, **73** từ abstract trên mục lục LICS và **47** từ HAL. Đây là mức tăng
khả năng thu thập dữ liệu, không phải ablation về chất lượng dự đoán. Chưa có
thí nghiệm chứng minh abstract cải thiện điểm Kaggle.

## Cách thu thập và đối chiếu

`scripts/harvest_fulltext.py` duy trì hàng đợi theo `(split, id)`, tìm liên kết
trang bài/PDF từ metadata và mục lục hội nghị, rồi theo liên kết View Paper.
Các nguồn được khảo sát gồm AAAI/KR, LICS, CAV và LPNMR; HAL cung cấp thêm
metadata, abstract và liên kết bản tác giả. Có thể nhập các liên kết tìm được
thủ công bằng CSV, không cần sửa metadata gốc.

Một DOI hoặc URL trả về được nội dung chưa đủ để chấp nhận abstract. Collector
đối chiếu tiêu đề, năm và bằng chứng từ trang nguồn; chỉ dùng metadata để tìm
kiếm, không gửi Label. Trường hợp nhận diện không chắc chắn được giữ để review.
Parser HTML giữ quan hệ giữa tiêu đề bài, đoạn abstract và liên kết PDF để tránh
gán abstract của bài bên cạnh hoặc lấy tên tác giả làm nội dung.

Với PDF, pipeline đọc tối đa ba trang đầu bằng chế độ plain/layout. OCR là
fallback cho tài liệu ảnh và phải qua kiểm tra chất lượng; lượt này không có
abstract OCR thực tế nào được chấp nhận. Smoke test OCR dùng fixture riêng,
không được nhập vào dữ liệu. Nội dung lưu là abstract trích từ nguồn, không phải
bản tóm tắt sinh lại. HTTP cache, PDF gốc, text trích xuất, hash, URL và thời điểm
thu thập được giữ để truy vết. Pipeline dừng ở nguồn bị chặn, không vượt captcha
hoặc paywall và không tắt xác minh TLS.

## Sửa lỗi ranh giới Abstract

Kiểm tra bổ sung phát hiện **11 candidate PDF** kéo dài sang phần thân bài do
heading không chuẩn, ví dụ “Maze Navigation”, hoặc do phần thân bài không có
heading Introduction. Đã sửa các ID `309`, `1071`, `1090`, `1124`, `1129`,
`1233`, `1145`, `1061`, `1060`, `1230`, `1050`.

Parser mới kết hợp vị trí văn bản với font và kích thước chữ từ PDF: nhận diện
heading lớn hơn phần abstract hoặc chuyển sang font thân bài. Kiểm tra liên
tiếp nhiều đoạn và vị trí đầu dòng giúp tránh cắt nhầm khi gặp công thức có
font lớn. Paragraph gap ngay sau nhãn Abstract được bỏ qua; abstract nhiều đoạn
được giữ khi có ranh giới kết thúc rõ ràng. Footer chỉ được dùng làm mốc kết
thúc trong trường hợp PDF một trang.

Candidate cũ vẫn được giữ và đánh dấu superseded; candidate thay thế có offsets,
phương pháp xác định ranh giới và bằng chứng font. Xem
[`boundary-repair.json`](../artifacts/abstracts-v4/boundary-repair.json).
Chạy lại sửa chữa cho kết quả CSV và candidates giống hệt theo SHA-256; bằng
chứng nằm trong `quality-review/rerun-validation.json`.

## Phần còn thiếu

| Trạng thái | Số bài | Ý nghĩa |
|---|---:|---|
| access_blocked | 303 | Truy cập bị chặn hoặc có lỗi truy cập/TLS ở nguồn |
| no_source_url | 301 | Chưa tìm được URL nguồn phù hợp |
| metadata_only | 57 | Có metadata nhưng chưa có abstract chấp nhận được |
| identity_review | 17 | Cần xác nhận đúng bài trước khi nhận nội dung |
| fulltext_no_extractable_abstract | 10 | Có nguồn toàn văn nhưng chưa trích được abstract đạt yêu cầu |
| Tổng | 688 | Giữ nguyên trong danh sách review |

Không còn bài chưa có abstract mà có URL đã biết nhưng chưa có lần thử nào trong
hàng đợi. Điều này không có nghĩa đã tìm hết mọi URL công khai hoặc mỗi URL đều
đã tải được. Một số nguồn bị dừng theo host khi gặp hạn chế truy cập.

Bước tiếp theo nên tập trung tìm bản tác giả/repository cho 303 bài bị chặn,
tìm URL mới cho 301 bài chưa có nguồn, rồi review 17 trường hợp đối chiếu. Với
10 bài có toàn văn, cần kiểm tra PDF để xác định có abstract riêng hay không.
Không thể bảo đảm 100% vì một số bản ghi có thể là proceedings, bài không có
abstract hoặc tài liệu không công khai.

## Tệp bàn giao và kiểm tra

- [`papers_abstracts.csv`](../artifacts/abstracts-v4/papers_abstracts.csv): đủ 3.090 bản ghi, gồm cả bài còn thiếu.
- [`train_abstracts.csv`](../artifacts/abstracts-v4/train_abstracts.csv) và [`test_abstracts.csv`](../artifacts/abstracts-v4/test_abstracts.csv): ghép theo `id` dạng chuỗi trong từng split.
- [`manual-review.csv`](../artifacts/abstracts-v4/manual-review.csv): 688 bài cần xử lý tiếp.
- [`fulltext-gains.csv`](../artifacts/abstracts-v4/fulltext-gains.csv): 265 bài bổ sung so với v3, dùng nội dung đã sửa.
- [`manifest.json`](../artifacts/abstracts-v4/manifest.json), [`validation.json`](../artifacts/abstracts-v4/validation.json), [`comparison.json`](../artifacts/abstracts-v4/comparison.json): provenance, audit và đối chiếu phiên bản.

**22 unit tests đạt** cho collector/parser, gồm ranh giới font, công thức inline,
abstract nhiều đoạn, title/link association và xử lý nguồn bị chặn. Audit xác
nhận đủ khóa dữ liệu, hash đầu ra, bằng chứng cache cho candidate được chấp nhận,
145 candidate PDF fulltext, offsets và bằng chứng font. Audit tự động không thay
thế việc đọc thủ công mọi abstract.

Runtime mô hình giữ nguyên hash
`3d2c6e7133280b46f224a5088ca07e5a10b4338542588dda76a1eb46efc3f634`.
Các dependency thu thập chạy qua `uv --with`, không thay lock của mô hình.

## Lệnh tái kiểm tra và tiếp tục

Chạy trong thư mục `src` bằng PowerShell. `--offline` yêu cầu dependency đã có
trong cache; truy cập website vẫn cần mạng khi chạy stage thu thập.

```powershell
$env:UV_CACHE_DIR = Join-Path (Get-Location) '.uv-cache'
uv run --offline --locked pytest -q tests/unit/test_abstract_collection.py tests/unit/test_fulltext_harvest.py
uv run --offline --locked --with pypdf==6.21.1 python scripts/repair_pdf_boundaries.py --dataset artifacts/prepared-v1/dataset.json --out artifacts/abstracts-v4
uv run --offline --locked python scripts/audit_abstract_collection.py --dataset artifacts/prepared-v1/dataset.json --out artifacts/abstracts-v4
```

Lệnh thu thập resumable, chỉ cần chạy khi muốn tìm thêm dữ liệu:

```powershell
uv run --offline --locked --with certifi==2026.10.19 --with pypdf==6.21.1 --with playwright==1.64.0 --with pypdfium2==5.14.0 --with rapidocr-onnxruntime==1.4.4 python -u scripts/harvest_fulltext.py --dataset artifacts/prepared-v1/dataset.json --out artifacts/abstracts-v4 --stage all --browser --ocr
```

`--stage export` chỉ tái xuất từ dữ liệu lưu. Dùng `--import-links links.csv`
để bổ sung nguồn; cột bắt buộc là `split,id,url`, tùy chọn `source_title,index_url`.
Không xóa cache để thử lại nguồn đang bị chặn. Sau khi nhận thêm dữ liệu, cần
audit và cập nhật lại thống kê trước khi sử dụng.
