# SPECTER2 proximity với abstract v5

## Kết quả đã kiểm tra

Encode v5 hoàn tất, mỗi array có3090×768,float32,finite/nonzero. Đã xác minh28 input/model/source file,70 batch checkpoint với identity/hash,thứ tự ID và tái dựng chính xác557 dòng encode mới từ các chunk. Không dùng nhãn.

- Vector title khớp tuyệt đối embedding cũ.
- 1862 dòng title+abstract không đổi khớp tuyệt đối vector cũ.
- 671 dòng thiếu abstract dùng exact title fallback, gồm test1032 đã loại abstract sai.
- 557 đầu vào mới đã encode; không đầu vào mới nào vượt512 token. Có555 dòng khác vector cũ với max absolute difference>1e-5;2 dòng còn lại có sai khác không vượt ngưỡng này, dù chuỗi input thay đổi.
- Audit khi encode replay4 title gốc có sai số tối đa1.91e-6, replay mẫu vector mới1.13e-6; đều dưới1e-4. Kiểm tra bật/tắt adapter cho vector khác nhau.

Audit sau khi người dùng chạy không inference lại; kiểm tra file/hash và reconstruct toàn bộ chunk. Bằng chứng `artifacts/specter2-abstracts-v5/post-run-verification.json`; thông số replay lúc encode ở `embedding-validation.json`. Chưa fit head,đánh giá score hoặc tạo submission mới.

Encoder mới tại `scripts/encode_abstracts_v5.py`, output riêng `artifacts/specter2-abstracts-v5/`. Giữ nguyên base `3447645e1def9117997203454fa4495937bfbd83` và proximity adapter `2081559630a80fc5851d8f798a05ba81e9468089`, đọc từ cache cũ sau kiểm tra hash. Không resolve revision mới hoặc tải model qua mạng.

Input chỉ gồm split/id/title/abstract, đúng thứ tự2494 train rồi596 test. Text là title + tokenizer.sep_token + abstract, không token_type_ids, max512, CLS pooling `last_hidden_state[:,0,:]`, float32, seed261, CPU8threads, batch8. Adapter/base frozen; không fine-tune hoặc dùng nhãn.

Title không đổi: tái sử dụng exact array từ original run. Title+abstract không đổi: copy exact vector cũ. Abstract thiếu hoặc bị loại: exact title fallback. Chỉ encode nội dung title+abstract thay đổi, deduplicate và batch theo token length. Đây là tối ưu tái sử dụng kết quả của cùng encoder, không phải trộn proximity/regression adapter.

Lệnh chạy:

Các đường dẫn và lệnh ở phần này ghi lại thao tác trong repo nghiên cứu. Bản nộp dùng embedding trong `active-inputs/` theo [README](../README.md).

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File D:\Code\261\DataMining\src\scripts\run_encode_abstracts_v5.ps1
```

Wrapper dùng uv offline/locked; encode overlay pin torch2.8.0, transformers4.51.3, adapters1.2.0, huggingface-hub0.36.2. Dependency/model đã có trong cache. Prepare đóng băng hash v5, metadata, vector cũ, model files, source và row mapping. Nếu tiếp tục sửa dữ liệu v5 sau prepare, encoder sẽ từ chối resume; cần kết thúc collection trước khi encode.

Có progress mỗi40 changed text và heartbeat30s. Checkpoint NPY+hash từng batch, commit metadata sau file array; chạy lại cùng lệnh để resume. Pause bằng `-Stage pause` ở terminal khác; chờ controller thoát code12 trước khi tắt máy. Pause ở biên batch; Ctrl+C có thể cần chạy lại batch chưa commit. Một process encode, không áp hard timeout/RSS cap.

Audit trong encode: active adapter, replay4 title gốc sai số<=1e-4, replay mẫu vector mới<=1e-4, vector có adapter khác base-only, shape3090×768/finite/nonzero, missing fallback exact, unchanged array exact. Input và checkpoint hash được xác minh lại khi resume.

Kết quả chính: `embeddings-title.npy`, `embeddings-title_abstract.npy`, `embedding-rows.json`, `encoder.json`, `encode-plan.json`, `embedding-validation.json`. File validation ghi counts/coverage/truncation/replay/hash. Chưa train head, đánh giá model hay tạo submission ở bước này. Thay đổi abstract chỉ có thể được đánh giá sau khi fit/score cùng fold trên vector mới.
