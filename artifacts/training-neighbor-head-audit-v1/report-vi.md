# Training neighbours và từng head: hai cơ chế lỗi khác nhau

08/11/2026. **Đã thay đối chứng proceedings và kiểm tra đúng training fold.**
Có cơ chế lặp đủ cụ thể để đặt giả thuyết về ensemble: **2383 và 1041 được
lexical head chọn, nhưng bước đưa title embedding vào baseline làm chúng rơi
khỏi top65%.** Tuy nhiên, năm ca Label1 đều đã được cả sáu head chọn; đổi blend
không có một head đang bỏ đúng để dựa vào ở các ca đó. Không dùng ID để đặt
trọng số riêng, không train hoặc thay active trong lượt chẩn đoán này.

## Phạm vi và cách lấy hàng xóm

Giữ tám anchor đã đọc ở audit trước và thêm 519 là high endpoint đã đọc của
hai inversion: **chín ca lỗi**, không bổ sung lỗi mới từ toàn corpus. Mỗi ca
được ghép một control có abstract, không phải proceedings, model xử lý đúng
và nằm **trong cùng outer batch**. Control được chọn bằng đọc loại đóng góp
từ shortlist trước khi xem training neighbours; không tối ưu theo kết quả
neighbours. Các control lần này đều là bài relevant được chọn đúng, có thể khác
Label của anchor; đây không phải chín cặp matched-label hay mẫu ngẫu nhiên.

Trong training scope tương ứng, lấy **top2 riêng cho ba view**:

- Hybrid word+character **title TF-IDF** đúng L của active, cosine sau chuẩn hóa;
  tái dùng vocabulary/IDF của model fit trên train, không fit lại vectorizer.
- Frozen **title embedding**, cosine; đây cũng là không gian của kNN active.
- Frozen **title+abstract embedding**, cosine, giữ nguyên missing handling.

Tie phá bằng ID chuỗi. Không đặt ngưỡng similarity sau khi xem nhãn. Mỗi query
chỉ tìm trong `train_ids` của chính outer fold; assert disjoint cả ID và
duplicate group với evaluation. Với control, cũng dùng training fold đó.
Các hàng xóm có thể thuộc evaluation của một fold khác, nhưng tuyệt đối không
thuộc evaluation fold đang truy vấn. Không dùng label để chọn hàng xóm.

Kết quả gồm **108 hàng neighbour**, 85 ID training duy nhất; cùng 18 query/control
thành **103 ID**. Đã đọc 82 abstract có sẵn; 21 ID thiếu abstract được đánh dấu,
không suy diễn nội dung từ title. Không mở rộng đọc toàn corpus. Trong 36 hàng
mỗi view, số thiếu abstract là TF-IDF 6, title embedding 10, joint embedding 11;
chúng có thể trùng ID. “Joint neighbour” của một bài thiếu abstract thực tế chỉ
có title trong input, không phải bằng chứng đã so sánh nội dung abstract.

[Plan khóa trước](audit-plan.json), [toàn bộ neighbours và similarity](training-neighbours.csv),
[từng cặp JSON](pairs-and-neighbours.json), [reading pack](reading-pack.md),
[nhận xét thủ công từng ca](case-notes.json).

## Đối chứng thay thế

| Ca lỗi → control đúng | Loại đóng góp được đối chiếu | Giới hạn |
|---|---|---|
| 2383 → 2602 (Label5) | Formal correctness/soundness/completeness | Workflow nets khác abstract interpretation |
| 664 → 1199 (Label4) | Định lý characterization/equivalence trong KR | Conflict-free realizability khác khung KR tổng quát |
| 1041 → 1929 (Label3) | ML phân tích traces phục vụ security/reverse engineering | Side-channel khác CAN; cross venue; metadata venue gốc còn vấn đề |
| 344 → 233 (Label4) | Lập luận khái niệm về AI ethics/safety và causality | Không phải đối chứng chính xác cho invited position paper; ID gốc 344 chưa resolve |
| 174 → 37 (Label4) | Đề xuất pipeline LLM → logic program | FrameNet/argument analysis khác decompilation phục vụ LP |
| 206 → 1882 (Label4) | Phương pháp và case study an toàn hệ tự hành có NN | ILP nhận diện biển báo khác VerifAI aircraft taxiing; cross venue |
| 1091 → 558 (Label5) | Tool ontology | Exact learning khác explanation |
| 367 → 1088 (Label3) | Symbolic clinical decision support | ASP donor matching khác argumentation clinical guidelines; cross venue |
| 519 → 506 (Label2) | Định lý complexity về knowledge/actions | FOND reversibility khác POL satisfiability; control không có Label5 |

Đối chứng mạnh hơn proceedings về loại đóng góp, nhưng không phải mọi cặp đều
cùng task. Không giấu các cặp chưa khớp hoàn toàn hoặc đổi control sau khi thấy
nhãn hàng xóm.

## Từng head trước blend

L: Logistic hybrid title TF-IDF; R: Ridge word TF-IDF + metadata; E: Ridge title
embedding; Cat: CatBoost title embedding; TA: Ridge joint title+abstract; kNN:
30-neighbour uniform title embedding. Đây là prediction đã lưu, đúng train scope.

Mỗi head được xếp hạng trên **toàn bộ batch gốc 436 bài**, cùng cutoff 284.
Rank ≤284 chỉ có nghĩa head đó đưa bài vào tập chọn nếu đứng riêng; không có
nghĩa head đã dự đoán đúng rating, thứ tự tối ưu hay có Score tổng tốt hơn.

| ID, Label | L | R | E | Cat | TA | kNN | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2383, 5 | **241** | 293 | 337 | 294 | 327 | 356 | 312 |
| 664, 5 | 346 | 303 | 348 | **284** | 299 | **209** | 336 |
| 1041, 4 | **222** | **264** | 361 | 342 | 385 | 379 | 337 |
| 344, 1 | 10 | 28 | 39 | 5 | 22 | 58 | 11 |
| 174, 1 | 24 | 50 | 45 | 13 | 29 | 9 | 13 |
| 206, 1 | 11 | 26 | 18 | 51 | 13 | 59 | 14 |
| 1091, 1 | 66 | 94 | 19 | 10 | 79 | 42 | 29 |
| 367, 1 | 34 | 41 | 44 | 57 | 27 | 118 | 32 |
| 519, 5 | 318 | 323 | 400 | 365 | 324 | 317 | 379 |

**Cả năm false positive đã sai ở tất cả primitive heads.** Ba trong bốn high-label
misses có ít nhất một head chọn; 519 không có head nào chọn. Đây chỉ là tóm tắt
chín ca chọn trước, không ước lượng tỷ lệ toàn corpus.

Các control cũng được đọc từng head, không chỉ active:

| Control | L | R | E | Cat | TA | kNN | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2602 | 85 | 151 | 310 | 290 | 114 | 240 | 207 |
| 1199 | 81 | 65 | 58 | 54 | 138 | 186 | 82 |
| 1929 | 175 | 234 | 302 | 229 | 133 | 235 | 228 |
| 233 | 293 | 171 | 53 | 94 | 67 | 73 | 119 |
| 37 | 30 | 23 | 65 | 42 | 61 | 61 | 44 |
| 1882 | 86 | 95 | 171 | 119 | 96 | 228 | 108 |
| 558 | 37 | 68 | 59 | 89 | 114 | 54 | 52 |
| 1088 | 113 | 151 | 222 | 145 | 209 | 130 | 154 |
| 506 | 88 | 31 | 190 | 128 | 123 | 140 | 118 |

[198 hàng raw score/rank của sáu heads và năm stages](head-ranks.csv).

### Điểm nào trong ensemble làm đổi membership?

Graph hiện tại: M=mix(L,R,.75), B=mix(E,M,.5), C=mix(Cat,B,.25),
F=mix(TA,C,.2), active=mix(kNN,F,.1), mỗi bước percentile lại toàn batch.

| ID | M lexical | B thêm E | C thêm Cat | F thêm TA | Active thêm kNN |
|---|---:|---:|---:|---:|---:|
| 2383 | **252** | 304 | 303 | 306 | 312 |
| 1041 | **229** | 305 | 315 | 333 | 337 |
| 664 | 339 | 354 | 347 | 345 | 336 |

**M→B là bước qua cutoff lặp lại ở 2383/1041.** Đây là quan sát trực tiếp từ
graph đã chạy, không phải attribution training. Với 664, Cat/kNN đứng riêng
chọn nhưng không đủ kéo baseline còn lại vào top65%; kNN thực tế cải thiện
rank345→336 chứ không phải làm xấu thêm. Với 519 mọi head đã bỏ ngay từ đầu.

Controls ngăn kết luận “embedding luôn làm hại”: 2602/1929 cũng có E ngoài cutoff
nhưng TA/lexical và graph cuối giữ được; control233 bị L bỏ nhưng dense heads
cứu vào. Ablation toàn hệ trước đã cho thấy bỏ mọi embedding làm outer giảm
**0.650782→0.630032**. Không đề xuất lặp phép bỏ embedding chung hoặc đổi slot
TA sang title-only vốn đã thử và giảm điểm. Xem [ablation toàn hệ](../global-feature-ablation-v1/findings-vi.md),
[tổng kết cuối](../global-feature-ablation-v1/final-findings-vi.md).

## Đọc hàng xóm: giống nội dung hay chỉ giống từ?

Mọi ID ở bảng dưới đều thuộc training fold tương ứng của query, kể cả khi chính
ID đó có prediction outer riêng ở fold khác. Label là nhãn training development.
Đủ top2 cho cả anchor **và control** nằm trong CSV/JSON; bảng này nêu bằng chứng
nội dung quyết định thay vì lặp 108 hàng.

| Ca | Training neighbours và khác biệt đã đọc | Giả thuyết còn đứng vững |
|---|---|---|
| 2383 | **1634 Label2** đứng đầu cả ba view: cùng workflow nets/generalised soundness, nhưng termination/MILP khác reset arcs và undecidability. Title neighbour2581 là comonadic guarded logic, khác task. Control2602 có joint2832 Label2 đúng họ abstract interpretation | Có ví dụ rất gần, nên không nói thiếu hoàn toàn task coverage. Rating thấp hơn trên bài gần cộng với blend suppress là vấn đề cụ thể; chưa biết preference nào phân biệt 2/5 |
| 664 | TF-IDF1661/2861, đều Label3: “realizability” của reactive LTL/Krivine, không phải argumentation. Title embedding3071 Label1 là Petri nets. **Joint916 Label1,1198 Label3** đúng họ argumentation/strong equivalence. Control1199 cũng có1198 và LPMLN381 Label1 | Polysemy và title-space task mismatch có bằng chứng; joint đã sửa được một phần lân cận. Không thể nói mọi representation đều không thấy nội dung đúng |
| 1041 | TF-IDF728/649, Label4: explainable clustering, khác crypto attacks. **Embedding1026 Label2** đúng horizontal SCA nhưng thiếu abstract; joint1029 Label1 cũng thiếu. Control1929 có neighbours data-driven synthesis1885 và automotive verification2175 | Title keywords và task bị lẫn; training có đúng chủ đề nhưng thiếu nội dung. Không gọi toàn bộ thiếu dữ liệu vì1026 tồn tại; không lấy abstract khác phiên bản để lấp ngay |
| 344 | Title91 Label4 là dạy computational thinking bằng ASP;170 Label5 là position paper legal LP. Joint183 Label3 là deontic paradox/ethical Pac-man;1269 Label1 chỉ proceedings. Control233 gần causal games1766 và causal agents648, khác task | Có LP/normative examples nhưng chưa phải cùng ethics task. Identity344 còn chưa rõ; không dùng để khẳng định thiếu preference hay phạt position papers |
| 174 | **178/702/588 đều Label5**: LLM→ASP, reasoning/explanations; khác FrameNet subclaims của query. 178 đánh giá ba NLU task, query minh họa một example. Nhưng **control37 Label4 cũng chỉ sketch LLM→logic**, cùng training702 | Bài thực sự gần có nhãn khác mạnh; khác độ đầy đủ thí nghiệm chưa giải thích nhất quán. Mọi head đã cao, không phải riêng blend. Chưa được kết luận nhãn sai |
| 206 | **83 Label2,144 Label1** đều AV perception + commonsense reasoning;938 Label5 là ILP giải thích SVM, không phải stop-sign robustness. Control1882 cùng kiểu safety case study nhưng joint1727 Trainify Label1 cũng rất gần | Có negative training gần, nên không nói model thiếu mọi negative. Shared application/ILP chưa phân biệt task hoặc preference. 206 có nguồn đúng nên không quy về join |
| 1091 | 960 Label2 là EL interpolation,752 Label2 ABox repair,611 Label4 query learning: cùng ontology, khác exact-learning tool. Control558 là OWL explanation tool; **joint1146 Label1 iCon cũng là tool giải thích/proof ontology** | Tool ontology rất gần loại đóng góp vẫn có nhãn khác. 1146 là neighbour của control, không gán nhầm thành top2 của query. Top2 chưa chứng minh không có exact-learning example ở xa hơn |
| 367 | 328/186 Label5 là ASP explanation tools, không phải donor matching;2745 Label3 “matching” μ-logic chỉ giống từ và thiếu abstract. 1005 Label5 nói clinical mortality nhưng thiếu abstract. Control1088 là symbolic clinical support, gần ABA+1220 Label2 và1115 Label2 thiếu abstract | Không dùng keyword explanation/matching hoặc medical để suy nhãn. Một phần coverage nội dung chỉ có title. Control đúng cùng ứng dụng bác bỏ quy tắc phạt ứng dụng y tế |
| 519 | **Joint978 Label4** cùng reversibility/complexity/reverse plans;831 Label2,312 Label3 cùng reversibility nhưng deterministic/uniform/STRIPS, khác weak/strong FOND. Control506 có joint650 Label4 đúng họ POL complexity | Có positive training rất gần mà mọi head vẫn thấp; không chỉ thiếu ví dụ/regularization. Khác nondeterminism hiện trong text nhưng chưa chứng minh đó là tiêu chí Label5 |

Không có cặp nào ở đây được xác nhận là cùng nội dung hoàn toàn nhưng nhãn
khác. “Rất gần” chỉ nói cùng task/phương pháp/loại đóng góp ở mức đã đọc, vẫn
có khác biệt kỹ thuật. Do đó preference thiếu là giả thuyết; chưa kết luận nhãn
sai. Không diễn giải cosine0.95 thành95% nội dung giống nhau, và không so các
giá trị cosine giữa TF-IDF với embedding như cùng một thang có ngưỡng chuẩn.

## kNN: phần nào thực sự xác định được từ training examples?

Với Ridge/Logistic/Cat, nearest neighbours chỉ là **proxy để đọc lân cận**,
không phải danh sách ví dụ ảnh hưởng lớn nhất. Không có leave-one-training-out,
gradient influence hoặc SHAP trong lượt này. Riêng kNN uniform30, có thể
kiểm tra trực tiếp mean nhãn của 30 title neighbours; cả 18 query/control đều
khớp cached prediction trong tolerance1e-10.

| Ca lỗi | Mean Label của kNN30 | Số Label1 | Số Label4 | Số Label5 |
|---|---:|---:|---:|---:|
| 2383 | 1.9000 | 13 | 3 | 0 |
| 664 | 2.5667 | 9 | 7 | 1 |
| 1041 | 1.7667 | 17 | 1 | 1 |
| 344 | 3.4000 | 8 | 5 | 12 |
| 174 | 4.0667 | 0 | 8 | 15 |
| 206 | 3.3667 | 4 | 8 | 9 |
| 1091 | 3.4667 | 5 | 11 | 9 |
| 367 | 2.9667 | 8 | 3 | 8 |
| 519 | 2.0667 | 11 | 3 | 0 |

174 có lân cận title toàn relevant nên kNN cao là điều tái tạo được. 2383/519
không có Label5 trong kNN30 nên mean thấp hơn rating query, dù có bài cùng họ
task. Điều này giải thích head kNN, **không chứng minh kNN là nguyên nhân duy
nhất của active**. Không đọc thêm toàn văn top30; chỉ đọc top2 đã khóa và ghi
histogram/ID phần còn lại ở [knn30-replay.json](knn30-replay.json).

## Cơ chế nào đủ để thiết kế thí nghiệm?

**Có bằng chứng trực tiếp cho “lexical–dense disagreement làm mất membership”**
ở hai ca, cùng bước M→B, có control cho thấy dense cũng cứu được bài khác.
Nếu mở thí nghiệm tiếp, câu hỏi nhỏ là: một cách kết hợp có xét disagreement
giữa các head, học/chọn chỉ bằng inner OOF và có lựa chọn giữ active, có giữ
được lợi ích dense mà tránh suppress lexical đúng không? Đây là giả thuyết để
đăng ký trước, chưa định ngưỡng, weight hay danh sách ID từ chín ca này. Cần
kiểm tra lịch sử recipe tương đương trước khi chạy; không khởi tạo lượt train.

**Năm false positive không có head bỏ đúng**, nên không hứa blend mới sẽ sửa
được chúng. Training examples thật sự gần nhưng Label khác (174/206 và cặp
tool ontology) là lý do cần hiểu task/preference cụ thể hơn; chưa phải bằng
chứng để thêm rule về ứng dụng, lý thuyết, medical, explainability hoặc mức
độ thực nghiệm. 519 cũng không phải thiếu toàn bộ task coverage vì có978.
Không có bằng chứng nhất quán đủ để chọn “thêm regularization” làm lời giải
chung cho cả chín ca.

**Giữ active.** Lượt này chỉ tạo chẩn đoán, không chọn lại blend/cutoff, không
dùng ID để chỉnh model, không sửa dữ liệu hoặc xuất submission. Mốc outer
0.650781709291 được replay; không báo một “điểm candidate” mới từ mẫu này.

## Kiểm chứng và tái lập

29 active baseline batches replay trước audit; 198 score/rank rows từ cached
heads và stages; 108 neighbour rows và tất cả query/control/train scopes được
kiểm tra; 18 kNN means đối chiếu cached prediction. Đối chiếu lại thứ tự, cosine,
train membership, provenance/model hashes trong [independent-verification.json](independent-verification.json).
[Completion và hash bảo toàn](completion-evidence.json), [source hashes](source-hashes.json).
Chỉ transform bằng TF-IDF đã fit và dùng vector cached; không fit head, không
encoder inference, không đọc nhãn holdout/test.

Script: `scripts/training_neighbor_head_audit.py`. Graph được cập nhật bằng
`graphify update .` sau thay đổi code; trạng thái thực tế ghi trong completion.
Development đã dùng nhiều lần và mẫu có chọn theo lỗi: exploratory, không phải
validation độc lập. Metric là local đã đối chiếu Evaluation được cung cấp;
official scorer chưa xác minh độc lập, không dự báo leaderboard.
