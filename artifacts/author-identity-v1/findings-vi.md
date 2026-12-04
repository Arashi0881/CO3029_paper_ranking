# Tên tác giả trong active: giữ active

03/11/2026. **Tên tác giả chưa giúp active chọn bài tốt hơn trong phép thử này.**
Pipeline chọn cấu hình bằng inner folds đạt outer **0.649561**, thấp hơn active
**0.650782**. Đã hoàn tất cả historical CV và panel; không đạt gate thay active.

## Active đã dùng thông tin tác giả nào?

Nhánh R dùng số tác giả và cờ thiếu, chưa mã hóa tên đầy đủ hoặc token tên.
Các nhánh còn lại dùng title/title embedding hoặc title+abstract. Việc dùng tên
để đối chiếu nguồn abstract trước đây không phải feature dự đoán tên tác giả.

Hai biến thể mới chỉ bổ sung vào R Ridge alpha=1: tập tên đầy đủ (`name_set`),
và tập tên đó kèm vị trí first/second/last (`name_set_roles`). Cùng vocabulary
được fit riêng trên train cho cả hai. Reuse vocabulary/scaler cũ của R; refit
94 R mở rộng trên 47 scope, không refit control R hoặc các head khác. Toàn bộ
ensemble được chấm lại với graph percentile và top65% nguyên như active.

Tên được chuẩn hóa NFKC, HTML-unescape, chữ thường và khoảng trắng; giữ initials,
dấu và punctuation. Không gộp tên gần giống, target encoding hoặc disambiguation.
Name-set dùng multi-hot chuẩn hóa theo số tên; roles dùng cùng tập tên, scale
1/sqrt(3). Vị trí là thứ tự metadata, không mặc định vai trò senior/PI.

## Độ phủ trước khi fit

Mỗi bài outer được so tên với đúng train của fold đó. Các cột singleton/repeat
dưới đây là nhóm loại trừ nhau: repeat có ít nhất một tên xuất hiện ở >=2 bài
train; singleton-only có tên từng gặp nhưng không có tên thuộc nhóm repeat.

| Fold | Số bài | Có tên từng gặp | Singleton-only | Repeat | Tên chưa gặp | Thiếu tên |
|---|---:|---:|---:|---:|---:|---:|
| outer-0 | 436 | 270 | 70 | 200 | 132 | 34 |
| outer-1 | 436 | 287 | 80 | 207 | 121 | 28 |
| outer-2 | 437 | 299 | 89 | 210 | 115 | 23 |
| outer-3 | 436 | 272 | 61 | 211 | 127 | 37 |
| outer-4 | 436 | 254 | 66 | 188 | 143 | 39 |
| Tổng | 2181 | **1382 (63.4%)** | **366** | **1016** | **638** | **161** |

Frequency trên đếm bản ghi bài train; nếu yêu cầu >=2 publication/duplicate
groups khác nhau thì repeat còn 1014. Coverage đủ để kiểm tra tín hiệu trên
nhiều bài, nhưng exact-name match chỉ là proxy cho danh tính người. Chi tiết
cả 47 context và support từng tên được lưu trước fit trong [coverage.csv](coverage.csv)
và các packet `coverage/<task>/coverage.json`.

## Điểm toàn ensemble

| Cấu hình | Outer Q | Outer R | Outer Score | Delta active | Historical CV | Panel 3 batch |
|---|---:|---:|---:|---:|---:|---:|
| Active | 0.540610 | 0.817411 | **0.650782** | 0 | **0.652439** | **0.631974** |
| Tập tên đầy đủ | 0.539984 | 0.815255 | 0.649649 | -0.001133 | 0.651327 | 0.630979 |
| Tập tên + first/second/last | 0.539607 | 0.814535 | 0.649147 | -0.001635 | 0.650481 | 0.630476 |
| Chọn bằng inner folds | 0.539550 | 0.815974 | **0.649561** | **-0.001220** | 0.650481 | 0.630476 |

Inner chọn active ở outer-0/1/3, roles ở outer-2, name-set ở outer-4; full-dev
chọn roles cho historical. Không chọn lại cấu hình bằng kết quả outer.

| Fold | Active | Tập tên | Tập tên + roles | Inner-selected |
|---|---:|---:|---:|---:|
| outer-0 | 0.673314 | 0.671386 | 0.665877 | 0.673314 |
| outer-1 | 0.634657 | 0.637532 | 0.637410 | 0.634657 |
| outer-2 | 0.642478 | 0.639227 | 0.638084 | 0.638084 |
| outer-3 | 0.652096 | 0.650443 | 0.651961 | 0.652096 |
| outer-4 | 0.651364 | 0.649656 | 0.652404 | 0.649656 |

Name-set tăng 1/5 fold, roles tăng 2/5; inner-selected tăng 0/5 (ba fold giữ
nguyên, hai fold giảm). Cả năm điều kiện gate đều không đạt: outer delta
-0.001220 so ngưỡng +0.003; 0 fold tăng so ngưỡng 4; mean 100 outer-half delta
-0.001221881; historical CV delta -0.001957994; mean 120 panel-half delta
-0.001374369. Panel-half khác mean 3 batch trong bảng. Không pooling prediction
giữa folds hoặc cắt lại top65% trong subgroup.

## Membership ở nơi kỳ vọng tín hiệu có ích

Trên **1382 bài có tên tác giả từng gặp trong train**, so với active:

| Cấu hình | Relevant thêm | Relevant mất | Nhãn 1 loại | Nhãn 1 thêm | Nhãn 4–5 cứu | Nhãn 4–5 mất | Nhãn 4–5 bỏ sót |
|---|---:|---:|---:|---:|---:|---:|---:|
| Active | — | — | — | — | — | — | 17 |
| Tập tên | 4 | 8 | 3 | 6 | 0 | 1 | 18 |
| Tập tên + roles | 6 | 11 | 3 | 6 | 1 | 2 | 18 |
| Inner-selected | **4** | **6** | **0** | **2** | **0** | **2** | **19** |

Inner-selected trong nhóm repeat thêm 4 relevant, mất 3 nhưng mất 2 bài nhãn
4–5; singleton-only thêm 0, mất 3 relevant. Vì vậy net relevant riêng một nhóm
không đủ kết luận tốt hơn. Toàn outer, selector thêm 5/mất 7 relevant và số
nhãn 4–5 bỏ sót tăng **25→27**. Hai biến thể cố định đều bỏ sót 26 bài nhãn 4–5.
Mỗi cấu hình vẫn chọn 1421 bài trên tổng 2181 bài outer.

Các nhóm unseen/missing cũng có thể đổi membership: refit R làm thay đổi hệ số
cũ và cạnh tranh thứ hạng toàn batch, dù block tên của bài đó bằng zero.
[Bảng nhóm đầy đủ](outer-membership-summary.csv); ID và nhãn thêm/mất nằm trong
`evaluations/<task>/evaluation.json`.

## Kiểm chứng và quyết định

4 unit tests; replay 29 active baseline batches; kiểm tra vocabulary train-only
và shared roles ở cả 47 context; replay native 47 control R và 94 R mới.
Verifier độc lập đối chiếu 87 full-batch và 660 half metrics bằng scalar oracle,
tính lại 58 membership packets, kiểm tra 423 input hashes và commit bảo toàn.
Tổng task cost của 94 fits là 8.442 giây; lần hoàn tất báo cáo không fit lại.

**Giữ active.** Coverage tên không quá thấp, nhưng biểu diễn tên chính xác và
vị trí tác giả trong R hiện tại chưa sửa được lỗi chọn bài hoặc giữ bài nhãn cao.
Không mở grid sau xem outer. Kết quả chỉ áp dụng cho biểu diễn, learner và
regularization đã đăng ký; chưa bác bỏ mọi cách dùng danh tính tác giả.

Development đã dùng nhiều lần nên đây là bằng chứng exploratory. Metric local
đã đối chiếu Evaluation nguyên văn được cung cấp; official scorer chưa được xác
minh độc lập. Không đọc nhãn holdout/test, thay active hay xuất submission.
Không còn lệnh chờ của lượt này.

[Báo cáo Q/R đầy đủ](reports/report.md), [từng batch và delta](per-batch.csv),
[kiểm chứng độc lập](independent-verification.json),
[thiết kế](../../../docs/author-identity-study.md).
