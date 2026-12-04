# Global feature ablation trên active — 02/11/2026

Đăng ký trước kết quả. Active `cefc5f66670792dcedb8`, top65% cố định. Replay
29baseline batches trước mọi ablation:5outer,21historical CV,3panel. Xếp hạng
riêng batch; không pooling prediction hoặc thay cutoff. Dùng đúng IDs/train
scope/duplicate-group boundaries và nguồn development2181. Không chọn variant,
blend hoặc hyperparameter theo kết quả. Không tự promote hoặc xuất submission.

## Graph active và nơi dùng feature

`M=mix(L,R,.75); B=mix(E,M,.5); C=mix(Cat,B,.25); F=mix(TA,C,.2); I=mix(kNN,F,.1)`.
Mix là percentile lồng nhau, không trải phẳng trọng số.

| Feature | Nhánh sử dụng trong active |
|---|---|
| Title word TF-IDF | L Logistic hybrid + R Ridge |
| Title character TF-IDF | L Logistic hybrid |
| Venue | R, one-hot có category thiếu |
| Year | R, median imputation/scaling + missing indicator |
| Authors | R, **số tác giả** + missing indicator, không dùng danh tính |
| Title dense embedding | E Ridge, CatBoost, kNN; title cũng nằm trong joint TA |
| Abstract | Chỉ TA Ridge title+abstract; thiếu abstract đang fallback title |
| DOI / danh tính tác giả | Không dùng, không có đóng góp trực tiếp để ablate |

“Bỏ từng feature” nghĩa bỏ toàn bộ đường nhận nhóm feature tương ứng; không
mask một cột trong một nhánh mà để đường khác nhận cùng input. Word/character
TF-IDF là nhóm biểu diễn lexical riêng, không có nghĩa xóa từ/ký tự khỏi title
đưa vào encoder. Bỏ title thô và bỏ embedding là hai phép khác nhau.

## Menu cố định

| Variant | Thay đổi toàn hệ |
|---|---|
| active | Đối chứng exact replay |
| drop_word_tfidf | L còn character-only; R còn metadata-only. Các dense paths giữ title. Tái dùng đúng frozen train-scoped primitives. |
| drop_character_tfidf | L word-only, các nhánh khác giữ nguyên |
| drop_all_tfidf | Bỏ L, R metadata-only, E giữ nguyên; không còn explicit TF-IDF ở bất kỳ nhánh active nào |
| drop_all_metadata | R word-only; mọi nơi nhận venue/year/authors đều đã bị loại |
| drop_venue / drop_year / drop_authors | Refit R Ridge alpha1 lsqr tol1e-6; loại cả giá trị và missing indicator/categorical missing tương ứng. Các model/feature khác đóng băng. |
| drop_all_embeddings | Bỏ E/Cat/TA/kNN; còn M lexical+metadata. Đây là structural ablation; do abstract chỉ đi qua TA nên abstract cũng mất. Không diễn giải riêng hiệu ứng semantic embedding với abstract. |
| drop_abstract | Trong **đúng slot TA**, thay joint title+abstract768/L2/Ridge.1 bằng title768/L2/Ridge.1 (cached E), giữ graph và trọng số. Đây là phép đo chính về phần thông tin abstract trên active. |
| drop_TA_branch | Bỏ hẳn slot TA, F=C, giữ kNN. Diagnostic learner removal, không gọi là abstract-only effect. |
| abstract_only_in_TA (sau encode) | TA dùng cùng frozen encoder, title rỗng, chỉ abstract; Ridge.1 và weight .2 giữ nguyên. Vẫn có title ở các nhánh khác. |
| drop_title (sau encode) | Bỏ title lexical khỏi L/R; L bị loại, R dùng metadata-only đã lưu; bỏ E/Cat/kNN title. TA thay bằng abstract-only, giữ slot .2 với Rmeta .8. Không có title fallback. |

Khi loại một nhánh khỏi nested mix, nhánh còn lại kế thừa đầu ra tại node đó;
không biến score của nhánh bị bỏ thành zero rồi percentile như một feature mới.
Bỏ title thay đổi cả cấu trúc và lượng thông tin, nên delta không phải đóng góp
causal cộng được. Abstract tự nhắc lại title trong nội dung không bị sửa; chỉ
loại trường title làm input riêng, tránh thay đổi văn bản abstract hậu nghiệm.

## Refit và đối chứng feature

Tái dùng caches L/R/E đúng29scope từ baseline-ablation-v1, raw Cat/TA/kNN từ
parent active. Full metadata R được dựng lại29lần train-only để kiểm tra rawscore
≤1e-10 và exact priority parity với R đã lưu trước khi tách3feature. Các fit
parity này chỉ là kiểm chứng tái lập, không phải thử lại target để chọn model.
Sau đó87refit Ridge nhỏ cho3metadata ablations. Tất cả vocabulary/imputation/
scaling fit trên task train; không dùng evaluation labels cho preprocessing.
Không có inner search mới vì hyperparameter và chính sách đã chốt trước.

Abstract-only cần inference mới; không có full training encoder. Chỉ dùng2181
development records, checkpoint SPECTER2 base+proximity và tokenizer đúng phiên
bản đã lưu. Input là `SEP + abstract` (title rỗng), max512, CLS, CPU4threads,
batch8. Missing abstract = **zero vector**, dự đoán Ridge về intercept; tuyệt
đối không fallback title. Không thêm missing indicator mới hoặc loại bài thiếu
abstract khỏi evaluation. Chunk checkpoint/pause/resume, lưu chi phí từng chunk,
kiểm tra title checkpoint replay trước inference và abstract replay sau inference.
Sau encode fit29Ridge.1 nhỏ, báo riêng standalone title/joint/abstract-only.

## Kết quả sẽ báo

Q/R/Score và delta từng batch/fold, mean riêng outer/CV/panel; số selected,
relevant thêm/mất, nhãn1 loại/thêm, high missed và IDs. Giữ parent halves và
priorities full-batch, không recutoff half. Main và optional report riêng để
không thay hồ sơ đã hoàn thành. Development đã dùng nhiều lần: exploratory,
không phải independent validation. Metric local khớp Evaluation người dùng gửi,
chưa xác minh official scorer code, không suy ra điểm Public/Private.

## Lệnh từ D:\Code\Datamining

```powershell
# Chuẩn bị; không train encoder
powershell -NoProfile -ExecutionPolicy Bypass -File DataMining/src/scripts/run_global_feature_ablation.ps1 -Stage prepare
# Replay và Ridge refits nhỏ
powershell -NoProfile -ExecutionPolicy Bypass -File DataMining/src/scripts/run_global_feature_ablation.ps1 -Stage run
powershell -NoProfile -ExecutionPolicy Bypass -File DataMining/src/scripts/run_global_feature_ablation.ps1 -Stage verify
# LỆNH DÀI: tự chạy abstract-only inference, sau đó tự chấm hai biến thể còn lại
powershell -NoProfile -ExecutionPolicy Bypass -File DataMining/src/scripts/run_global_feature_ablation.ps1 -Stage encode
# Sau encode: replay không fit mới
powershell -NoProfile -ExecutionPolicy Bypass -File DataMining/src/scripts/run_global_feature_ablation.ps1 -Stage verify-abstract
```

`-Stage pause` yêu cầu dừng giữa các batch encode; `-Stage resume` dùng lại chunk
đã commit và tiếp tục tới optional evaluation. Ctrl+C có thể phải làm lại chunk
chưa commit. Không chạy hai controller trên cùng output cùng lúc. Không có
ngân sách tích lũy; vẫn lưu thời gian. Không sửa environment lock hoặc artifact
active. Lượt chuẩn bị không tự chạy inference dài.
