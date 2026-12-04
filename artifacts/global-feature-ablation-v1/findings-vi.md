# Ablation feature toàn hệ trên đúng active

Ngày 02/11/2026. **Phần replay và metadata refit đã hoàn tất.** Giữ active
`cefc5f66670792dcedb8`, top65%, nguyên weights và sequential percentile graph;
không tune hoặc thay submission. Hai biến thể cần abstract-only inference vẫn
đang chờ người dùng chạy lệnh dài, không gộp thành kết quả đã hoàn tất.

## Kết quả chính

| Feature/đường dữ liệu bị loại | Outer Score | ΔOuter | ΔHistorical CV | ΔPanel |
|---|---:|---:|---:|---:|
| Không loại — active | **0.650782** | — | — | — |
| Word TF-IDF ở mọi nhánh lexical | 0.643767 | −0.007015 | −0.004939 | −0.003514 |
| Character TF-IDF ở mọi nhánh lexical | 0.650042 | −0.000740 | −0.001969 | −0.003286 |
| Toàn bộ TF-IDF | 0.630280 | −0.020502 | −0.020470 | −0.011999 |
| Toàn bộ metadata | 0.648671 | −0.002111 | −0.000982 | −0.000152 |
| Venue | 0.650097 | −0.000684 | −0.001067 | +0.000851 |
| Year | 0.649680 | −0.001101 | −0.000516 | +0.000007 |
| Authors count/missing | 0.650153 | −0.000629 | −0.000108 | +0.000891 |
| Toàn bộ embedding E/Cat/TA/kNN | 0.630032 | −0.020749 | −0.015188 | −0.007335 |
| Abstract: thay joint TA bằng title-only cùng slot | 0.648108 | −0.002674 | −0.002316 | −0.002815 |
| Bỏ hẳn nhánh TA — structural control | 0.648447 | −0.002335 | −0.001164 | −0.000730 |

Outer là mean5fold; historical CV mean21fold; panel mean3batch, không phải
mean120halves. Không trộn raw scores giữa folds. Q/R/Score và delta đầy đủ từng
batch/fold có tại [báo cáo chính](reports/main/report.md),
[per-batch.csv](reports/main/per-batch.csv), [JSON](reports/main/report.json).
JSON còn có IDs membership thay đổi và100outer/120panel half metrics.

## Đọc đúng mức đóng góp

**Lexical và dense representation bổ sung nhau.** Bỏ toàn bộ TF-IDF hoặc toàn
bộ embedding đều giảm khoảng0.02outer, và giảm cả historical/panel. Những delta
không cộng được thành tổng feature importance: ensemble có tương tác và nested
percentile. Bỏ embedding cũng làm mất abstract vì TA là đường abstract duy nhất.

**Abstract có đóng góp trong đúng active hiện tại.** Phép chính giữ slot TA,
cùng768chiều/L2/Ridge alpha.1 nhưng thay input title+abstract bằng title-only từ
cached E; không đồng thời bỏ learner hoặc đổi weight. Q giảm0.001801212,
R giảm0.004311390, Score giảm0.002673535. Chỉ1/5outer fold tăng; historical CV
vàpanel đều giảm. Bỏ abstract làm thêm16relevant nhưng mất22, thêm14nhãn1 và
loại8, high missed26so với25active. Đây là tác động có điều kiện trên encoder,
coverage abstract và graph này, không chứng minh abstract giải thích hết oracle
headroom hoặc encoder hiểu đúng chi tiết nội dung.

**Venue/year/authors có tác động nhỏ, không ổn định trên mọi track.** Ở outer,
bỏ year giảm nhiều nhất trong3field (0.001101); bỏ venue giảm0.000684; bỏ số
tác giả giảm0.000629. Các field đều giảm CV trung bình nhưng authors giảm rất
ít, trong khi venue/authors tăng panel. Không coi đây là bằng chứng nhân quả
hoặc xếp hạng ổn định trên leaderboard. Bỏ chung metadata có tương tác, không
bằng tổng ba delta. Hiện chưa có lý do thay active theo các diagnostics này.

Authors ở đây là **số tác giả và missing indicator**, không có tên/danh tính
tác giả. DOI không nằm trong active. Không gọi các ablation này là thử DOI
hoặc author identity. Missing indicators đi cùng field đều bị loại khi ablate.

Word/character TF-IDF là nhóm feature explicit; embedding vẫn nhìn thấy title.
Các hàng lexical/metadata đã từng được nghiên cứu ở baseline B nhưng nay đã
đối chiếu consumer graph: B là nơi duy nhất active nhận những nhóm này, nên
loại chúng khỏi B cũng loại đường input explicit đó khỏi toàn hệ. Các hàng mới
là metadata tách3field, global dense removal và abstract slot-controlled.

## Còn chờ: title toàn hệ và abstract-only

Không thể gọi việc xóa TA là đo abstract thuần, hoặc xóa vài nhánh title là
“bỏ title toàn hệ” trong khi joint TA vẫn chứa title. Vì vậy đã chuẩn bị thêm:

1. **abstract_only_in_TA:** chỉ đưa abstract vào frozen encoder và Ridge TA,
   giữ các nhánh khác. Báo standalone title/joint/abstract-only riêng.
2. **drop_title:** loại title khỏi L/R/E/Cat/kNN, R còn metadata; TA chỉ còn
   abstract, giữ slot weight .2. Nhánh bị loại không được lén nhận title qua
   fallback. Đây là ablation thông tin kèm structural pruning, không phải
   phép giữ nguyên số learner.

Development2181bài:1736có abstract cần encode,445thiếu abstract dùng zero vector,
Ridge dự đoán theo intercept ở hàng đó. Không loại bài thiếu khỏi evaluation,
không fallback title, không thêm missing feature mới. Encoder/checkpoints và
tokenizer đã có; không thu thập dữ liệu mới hoặc dùng nhãn holdout/test.

**Lệnh dài để người dùng tự chạy**, từ `D:\Code\Datamining`:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File DataMining/src/scripts/run_global_feature_ablation.ps1 -Stage encode
```

Lệnh encode offline, checkpoint từng batch8, CPU4threads; sau encode tự fit
29Ridge nhỏ và chấm hai biến thể. Kết quả riêng tại `reports/abstract-only/`.
Pause bằng cùng launcher `-Stage pause`, tiếp tục `-Stage resume`. Không chạy
hai controller cùng lúc. Sau khi xong có thể replay không fit:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File DataMining/src/scripts/run_global_feature_ablation.ps1 -Stage verify-abstract
```

## Kiểm chứng và giới hạn

4tests về bỏ cả value/missingness, loại mọi dense/title consumer trong graph,
giữ slot khi bỏ abstract, zero normalization và JSON counts. Baseline29batch
đã replay. Reconstruct29Ridge R full-feature để đối chiếu rawscore/priority trước
87refit metadata; tất cả parity đạt. Native replay87model,319full-batch metric
và2420half metrics được đối chiếu scalar oracle riêng;945input hashes bảo toàn.
Chi phí116Ridge fits/parity khoảng8.10giây task time, không tính toàn bộ thời gian
kiểm tra/đọc cache. Không chạy encoder dài trong lượt này; source/plan đã khóa.

Development đã được dùng nhiều lần: các kết quả là exploratory, không phải
validation độc lập. Metric local khớp Evaluation nguyên văn được cung cấp,
chưa kiểm chứng official scorer code; không dự báo Public/Private. Không đổi
active hoặc xuất submission. Xem [thiết kế](../../../docs/global-feature-ablation.md)
và `main-independent-verification.json`.
