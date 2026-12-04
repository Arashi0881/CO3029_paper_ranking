# CE chọn epoch bằng inner: gần ngang active, chưa đạt gate

08/11/2026. **Giữ active.** Đã hoàn tất outer của nhánh Kaggle sau khi chọn
epoch/blend bằng inner. Adapter đạt **0.650788550000**, active **0.650781709291**;
delta **+0.000006840709** quá nhỏ so với ngưỡng +0.003. Tăng3/5fold, không đủ4.
Không chạy historical/panel, thay active hoặc xuất submission.

## Kết quả toàn ensemble

| Phương án | Q | R | Outer Score | Delta active |
|---|---:|---:|---:|---:|
| Active | .540609754029 | .817410587659 | **.650781709291** | 0 |
| Frozen, epoch/blend chọn inner | .539836013590 | .816691163198 | .649989873507 | −.000791835784 |
| Adapter, epoch/blend chọn inner | .541250513374 | .815979474485 | **.650788550000** | +.000006840709 |

Mean Q tăng nhưng mean R giảm; Score gần như triệt tiêu nhau. Mỗi metric lấy
mean đúng5outer batches, không pooling prediction/priority giữa folds. Harmonic
mean được tính mỗi batch rồi mới lấy mean, không tính từ meanQ vàmeanR.

| Fold | Epoch / blend adapter | Active | Candidate | Delta |
|---|---|---:|---:|---:|
| outer-0 |5 / .3|.673313688|.664119899|−.009193789|
| outer-1 |8 / .3|.634657348|.643414871|+.008757523|
| outer-2 |3 / .3|.642477734|.636490834|−.005986900|
| outer-3 |8 / .3|.652096175|.653672099|+.001575923|
| outer-4 |8 / .3|.651363601|.656245048|+.004881447|

Gate: delta+.000006841 <+.003;3positivefolds <4;mean100halfdelta+.000144108
đạt điều kiện>=0. Hai điều kiện đầu fail nên toàn gate fail. Không chọn lại
epoch hoặc weight bằng bảngouter. Không suy diễn mỗi fold thắng/thua do một
thuộc tính nội dung duy nhất từ bảng này.

## Membership

Adapter thêm29/mất31relevant, loại21/thêm23bài nhãn1. Cứu3/mất2bài nhãn4–5,
highmiss25→24. Giảm1highmiss chưa đủ để kết luận tốt hơn khi tổngScore gần như
không đổi vàrelevant giảm2. Các phương án vẫn chọn1421/2181uniqueouterIDs.
Frozen thêm1/mất2relevant,highmiss25→26. ID/Label chi tiết trong report.json.

## Đường cong inner trả lời được gì?

Mean mô tả trên15inner validation batches, có overlap giữa outer scopes;
không phải15đánh giá độc lập. Score dưới đây dùng **cùng blend.3** toànensemble
ở mỗi epoch, không dùng để chọn lại một epoch toàn cục sau khi xem outer.

| Epoch adapter | Train endpoint CE | Validation CE | Inner ensemble Score (w=.3) |
|---|---:|---:|---:|
|1|1.402526|1.424234|.635047|
|2|1.231978|1.334809|.639839|
|3|1.104562|1.329481|.640894|
|5|.829297|1.430873|.641411|
|8|.493509|1.828639|.641033|

Train CE giảm mạnh nhưng validation CE tăng sauepoch3. Điều này cho thấy loss
phân loại trên validation không tiếp tục cải thiện khi train lâu hơn trong
recipe này; không ủng hộ tự tăngepoch chỉ vì trainloss còn giảm. CE và Score
không cùng mục tiêu: Score có thể tăng nhẹ trong khi CE xấu đi. Mỗi scope vẫn
chọn5/8/3/8/8vàblend.3 bằng mean3innerScores như đã đăng ký.

Lượt CE3epochs cũ có primary .649242900; lượt này .650788550. Không quy toàn
bộ chênh lệch đó cho sốepoch: đây là nhánh CPU→CUDA và policy epoch/blend được
chọn lại trong menu đã khóa. Không phải đối chứng thay duy nhất epoch với cùng
trọng số/hardware. Cũng không suy ra toànactiveunderfit/overfit từ adapterCE.

## Phạm vi, chi phí và kiểm chứng

6selectedheads:5adapter,1frozen;reuseCPUepoch3đúngtraining scopes/AdamW, học
thêm17adapterepochs và5frozenepochs. Task ledger ghi1041.393sadapter +6.305sfrozen
=1047.698s (~17phút28giây) train mới trênTeslaT4. Không gồm inference, kiểm
chứng,upload hoặc training cũ; không phải tổngwall-clock hay chi phí tiền.
Basefrozen,dropoutoff,CE5nhãn,LR/seed/input/folds/graph/top65% không đổi.

Kaggle report ghi inner verification150heads/600curverows pass, nativeouter
replay6heads pass với crossdeviceprobabilityatol1e-5. Local review độc lập:
ZIPCRC/SHA256,7outputcommits/6modelbinaryhashes,addonmanifest,5lockeddecisions,
15fullmetrics,300halfmetrics và10membershippackets đều đạt. Local không load
Torch hoặc chạy lại nativeinference; không gọi hashchecks là nativeencoderreplay.
Halves giữ fullbatchpriority,không recutoff. No local train/newfits.

Branchouter fcb654054f69c05d8a087544fb6432e664a6d68dde65eaa2a60b16e80ad7a3f1
giữ riêng với CPU study; không claim CPU exact invariance pass. Toàn bộ lựa
chọn được khóa từinner trướcchấmouter;không cóouterlearningcurve.

**Kết thúc lượt này, giữ active;không còn lệnh train chờ.** Development đã dùng
nhiều lần, đây làexploratory. Localmetric khớpEvaluation được cung cấp;official
scorer chưa xácminh độc lập. Không dùng nhãn holdout/test,activation/submission.
Kết quả chưa có cơ sở dự báo cải thiện leaderboard.

[Báo cáo outer](outer-results/report.md), [JSON đầy đủ](outer-results/report.json),
[Kiểm chứng local](independent-local-review.json), [Verification Kaggle](outer-verification.json),
[Thiết kế](../../../docs/kaggle-ce-outer.md).
