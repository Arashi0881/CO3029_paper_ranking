# MLP nhỏ thay RidgeTA: giữ active

10/11/2026. **Đã hoàn tất đúng menu ReLU/Tanh/GELU và kiểm chứng checkpoint.
Primary inner-selected đạt 0.649631804441, thấp hơn active 0.650781709291.
Cả ba điều kiện gate outer đều fail. Đóng study; không historical/panel,
không mở grid, không thay active hoặc submission.**

## Điểm toàn ensemble là kết quả quyết định

| Phương án | Q | R | Outer Score | Delta active | Fold tăng | Mean100-half delta |
|---|---:|---:|---:|---:|---:|---:|
| A — Active RidgeTA | 0.540610 | 0.817411 | **0.650781709291** | 0 | — | 0 |
| B — MLP ReLU | 0.537964 | 0.814535 | 0.647959870128 | −0.002821839163 | 1/5 | −0.002815220445 |
| C — MLP Tanh | 0.540061 | 0.814533 | 0.649467679730 | −0.001314029561 | 2/5 | −0.001486962978 |
| D — MLP GELU | 0.538526 | 0.813821 | 0.648138607750 | −0.002643101541 | 1/5 | −0.002756089340 |
| **Inner-selected — primary** | **0.539659** | **0.815972** | **0.649631804441** | **−0.001149904850** | **1/5** | **−0.001294825020** |

Tanh cao nhất trong ba hàng MLP cố định, nhưng không chọn lại Tanh dựa vào
bảng outer. Cấu hình primary đã được chọn riêng trong từng outer scope bằng
mean Score toàn ensemble của đúng ba inner batches, sau trung bình raw
prediction của cả ba seed. Không chọn seed tốt nhất.

| Fold | Active | ReLU | Tanh | GELU | Inner chọn | Primary |
|---|---:|---:|---:|---:|---|---:|
| outer-0 | 0.673314 | 0.669523 | 0.666429 | 0.670434 | ReLU | 0.669523 |
| outer-1 | 0.634657 | 0.640095 | 0.637169 | 0.642431 | Tanh | 0.637169 |
| outer-2 | 0.642478 | 0.637993 | 0.642815 | 0.634574 | Active | 0.642478 |
| outer-3 | 0.652096 | 0.642355 | 0.651739 | 0.646005 | Tanh | 0.651739 |
| outer-4 | 0.651364 | 0.649834 | 0.649186 | 0.647250 | GELU | 0.647250 |

[Q/R/Score và half delta đầy đủ từng fold](per-fold.csv), gồm fixed A/B/C/D
và primary; [inner means/decisions](outer-results/report.json).

Gate primary: delta −0.001149905 so ngưỡng ≥+0.003; 1 fold tăng so ngưỡng ≥4;
half mean −0.001294825 so ngưỡng ≥0. Ba fold giảm, một giữ nguyên, một tăng.
Historical21CV/panel chưa chạy vì fail outer, không gọi full gate là pass.

## Membership: có cứu bài nhưng không tạo lợi ích tổng thể

2181 ID outer duy nhất; cả năm phương án vẫn chọn 1421 bài. Cộng counts theo
fold, không pooling raw prediction giữa các model; halves giữ selection từ
full batch, không chọn lại top65% trong subset.

| Phương án | Relevant thêm | Relevant mất | Nhãn1 loại | Nhãn1 thêm | Nhãn4–5 cứu | Nhãn4–5 mất | Nhãn4–5 bỏ sót |
|---|---:|---:|---:|---:|---:|---:|---:|
| Active | — | — | — | — | — | — | 25 |
| ReLU | 18 | 22 | 8 | 12 | 1 | 5 | 29 |
| Tanh | 16 | 20 | 9 | 13 | 1 | 1 | 25 |
| GELU | 20 | 25 | 9 | 14 | 2 | 3 | 26 |
| **Inner-selected** | **14** | **16** | **8** | **10** | **1** | **1** | **25** |

Primary không cải thiện số high-label bị bỏ sót; mất ròng hai relevant và thêm
ròng hai bài nhãn1. Số high-missed giữ nguyên không đủ để kết luận có lợi khi
Q/R/Score đều giảm. [CSV counts](membership-summary.csv); ID/Label thêm–mất
được lưu theo fold trong report.json và evaluations/*/evaluation.json.

## Phân biệt fit, head TA và toàn ensemble

| Head đứng riêng | Mean train MSE của trung bình3seed | Outer MSE | Standalone outer Score | Full ensemble Score |
|---|---:|---:|---:|---:|
| RidgeTA đối chứng | Không fit mới/không có train prediction trong packet đối chứng | **1.346556** | **0.617705** | **0.650782** |
| MLP ReLU | 0.464729 | 1.534030 | 0.602382 | 0.647960 |
| MLP Tanh | **0.071479** | 1.879610 | 0.600980 | 0.649468 |
| MLP GELU | 0.496247 | 1.545436 | 0.598129 | 0.648139 |

Các MSE/Score là mean theo năm outer batches, không rank chung prediction.
Train MSE của MLP ở bảng tính trên trung bình raw prediction của ba seed đã
refit, không phải mean của ba loss riêng; cả hai loại có trong artifact.
Standalone head cũng lấy top65% mỗi batch nhưng chỉ là chẩn đoán.

MLP giảm train loss rõ so với epoch0; Tanh fit training rất sát trong recipe
này nhưng không tổng quát hóa tốt hơn: outer MSE và standalone Score đều kém
RidgeTA. Curves stopping thường cho train loss tiếp tục giảm trong khi valid
loss chững hoặc tăng. Đây là dấu hiệu khoảng cách generalization của các head
đã thử, **không chứng minh mọi MLP đều overfit hoặc active toàn hệ underfit**.
Không có train MSE đối chứng Ridge trong packet để khẳng định MLP fit tốt hơn
Ridge trên training. Candidate còn dùng StandardScaler theo yêu cầu, trong khi
RidgeTA giữ transform L2 cũ: so MLP–Ridge bao gồm khác biệt preprocessing đó.

Tanh có standalone Score thấp hơn ReLU nhưng toàn ensemble cao hơn ReLU,
nhắc lại rằng thứ hạng standalone không quyết định mức bổ sung cho active.
Tuy vậy cả ba đều chưa cải thiện toàn ensemble; không có lý do triển khai.

## Epoch, đường cong và độ biến động giữa seeds

Max200 epoch/patience20 giống nhau. Epoch dưới đây do stopping-validation MSE
thuộc training scope chọn, không dùng evaluation labels:

| Activation | Outer epoch min / mean / max (15 trials) | Tất cả20 scope min / mean / max (60 trials) | Mean std raw prediction giữa3seeds trên outer | Mean std ensemble Score giữa3seeds theo fold |
|---|---|---|---:|---:|
| ReLU | 5 / 6.933 / 10 | 3 / 8.467 / 19 | 0.484431 | 0.002500 |
| Tanh | 15 / 21.400 / 31 | 15 / 44.133 / 148 | 0.522493 | 0.001426 |
| GELU | 5 / 6.133 / 9 | 3 / 7.183 / 19 | 0.498874 | 0.002906 |

Std prediction là population std trên ba seed trong từng bài, mean trong batch,
rồi mean năm batch; đơn vị rating, không phải độ bất định thống kê đã hiệu chỉnh.
Std Score chỉ là chẩn đoán các seed, không được chọn seed từ đó. Tanh có
stopping run dài nhất168 epoch, checkpoint cao nhất148; không trial nào chạm
trần200. Không đổi ngân sách hoặc mở grid sau quan sát đường cong.

- [Mọi epoch của cả20 scopes, CSV](all-curves.csv): 11134 hàng stopping/refit,
  có train MSE và stopping-validation MSE; refit không có evaluation curve.
- [180 trial: epoch, loss và chi phí](seed-diagnostics.csv).
- [45 seed metrics trên outer](seed-ensemble-metrics.csv).
- Hình theo fold: [outer-0](curves/outer-0.png), [outer-1](curves/outer-1.png),
  [outer-2](curves/outer-2.png), [outer-3](curves/outer-3.png),
  [outer-4](curves/outer-4.png). Nét liền/dashed là train/stop-valid; đường dọc
  là selected epoch. Hàng dưới là fresh full-training refit, không dùng nhãn outer.

## Recipe đã khóa và scope

Đã đọc AGENTS.md và tìm lịch sử: không thấy phép thử tương đương trong phạm vi
được ghi ở preflight/design. Active replay đúng 0.6507817092909528 trước candidate.
Registration `54574cb02001c811dfa58a304b8256ab15a6ba2e353f6699a7f0d115e25c1373`.

Chỉ dùng cached joint SPECTER2 title+abstract768/corpus v5; không encode,
fine-tune encoder hoặc nhập metadata mới. MLP24641 parameters, Linear768→32→1,
ReLU/Tanh/exact GELU, linear output, target Label/MSE. AdamW lr.001,
weight_decay.01 kể cả bias, batch64, betas(.9,.999), epsilon1e-8; không dropout,
BatchNorm, PCA, feature mới, scheduler, gradient clipping hay target scaling.

Xavier uniform gain1/zero biases; seeds261/262/263 và permutation generator
seed+104729. Trọng số khởi tạo giống hệt giữa activation cho cùng seed. Mỗi scope
có stopping split group-disjoint khoảng20% từ training IDs bằng hash group,
chung cho activation/seeds, không dựa vào nhãn. StandardScaler stopping chỉ fit
stopping-train; checkpoint chọn theo lowest validation MSE, strict improvement,
first exact tie, epochs1..200. Sau đó fit scaler mới trên full training scope,
khởi tạo model/optimizer lại và refit đúng selected epochs. Worker không nhận
scope-evaluation targets. Cả ba raw predictions được trung bình trước graph.

Giữ nguyên các head khác, graph percentile/weights/folds/groups/top65%. Chọn
A/B/C/D bằng ba innerfold ensemble Scores; tie1e-12 ưu tiên active rồi ReLU,
Tanh, GELU. Cả năm selection files được khóa sau khi135 inner trials hoàn tất
và trước bất kỳ outer checkpoint nào; kiểm tra thứ tự timestamp và hashes đạt.

## Kiểm chứng, chi phí và quyết định

6 tests đạt: leakage/group split, scaler train-only/worker targets, graph chỉ
thay TA, tie policy, identical initialization, stopping/refit reload/replay.
Sau run đã chạy riêng stage verify: **180 trial/360 checkpoint** replay bằng
Torch mà không fit mới; scaler mean/variance/transforms và fit IDs được đối
chiếu trên20 scope/40 scalers. Raw seed averaging và60 nhóm initialization
được kiểm tra. Baseline29 batches và graph47 contexts khớp;927 input hashes
bảo toàn. Scalar evaluator độc lập đối chiếu20 full ensemble,400 half và20
standalone head metrics;15 membership packets và gate đều khớp.

Chi phí ghi nhận: **180 trial,360 stopping/refit fits,10774 optimizer epochs,
261.748 task seconds** (~4.36 phút cộng thời gian từng trial). Chạy tối đa4
scope workers nên đây không phải wall-clock tổng. Chi phí gồm training và
checkpoint của trial, không bao gồm hết imports/controller/verification/plotting.
Runtime Torch2.8.0+cpu, FP32 deterministic, một Torch thread/worker. Không có
time/cost budget tự cắt thí nghiệm. Graph update hoàn tất4336nodes/17729edges.

**Giữ active; study kết thúc tại outer theo protocol.** Không chạy historical/
panel, không tự mở learning rate/width/weight decay/seed grid. Không kết luận
mọi MLP hoặc một activation đều vô ích: chỉ đánh giá recipe hữu hạn này với
embedding/scaler/scope đã khóa. Development đã dùng nhiều lần: exploratory,
không independent validation. Metric local đã đối chiếu Evaluation được cung
cấp; official scorer chưa được xác minh độc lập, không dự báo leaderboard.
Không nhãn holdout/test, activation hoặc submission; không còn lệnh chờ.

[Thiết kế](../../docs/mlp-ta-study.md), [báo cáo số gốc](outer-results/report.md),
[JSON](outer-results/report.json), [kiểm chứng](independent-verification.json),
[native/scalar verification](verification-outer.json), [completion](completion-evidence.json).
