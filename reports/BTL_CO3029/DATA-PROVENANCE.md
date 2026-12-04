# Nguồn dữ liệu và embedding CO3029

Bộ dữ liệu Kaggle gồm 2.494 bài train có nhãn 1–5 và 596 bài test. Bản test định dạng RTF đã được chuyển thành CSV. Tất cả ID được xử lý dưới dạng chuỗi và đối chiếu với embedding theo cặp `(split, id)`. [Dữ liệu cuộc thi](https://www.kaggle.com/competitions/assignment-data-mining-261/data)

Corpus v5 có 1.976 tóm tắt train và 443 tóm tắt test. Nguồn gồm Crossref, HAL, mục lục hội nghị và các trang HTML/PDF công khai. Quy trình đối chiếu dựa trên metadata như tiêu đề, DOI, tác giả và năm. Một tóm tắt gắn nhầm do tiêu đề chung đã bị loại. Repo dùng embedding đã đóng băng của corpus v5. [Hồ sơ thu thập](../../docs/abstract-quality-v5.md)

Hai ma trận embedding có 3.090 × 768 phần tử float32. SPECTER2 sử dụng base `allenai/specter2_base` tại revision `3447645e1def9117997203454fa4495937bfbd83` và proximity adapter `allenai/specter2` tại revision `2081559630a80fc5851d8f798a05ba81e9468089`. Active giữ encoder đóng băng. Đầu vào joint là tiêu đề nối token phân cách và tóm tắt, tối đa 512 token. Vector lấy từ vị trí CLS. Bài thiếu tóm tắt dùng đúng vector tiêu đề. [SPECTER2](https://github.com/allenai/SPECTER2)

Các lệnh train và infer bàn giao dùng hai ma trận đã khóa. [Danh mục checksum và đường dẫn nguồn](input-manifest.json)
