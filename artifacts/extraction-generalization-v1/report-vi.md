# Kiểm tra khả năng khái quát của bộ trích: đóng hướng mở rộng rules

03/11/2026. **Không quay lại ranking.** Đã đọc40abstract ngoài pilot trước khi
xem output, thử một sửa đổi method có phạm vi xác định, rồi kiểm tra trên40bài
mới khác. Bản sửa tăng số output nhưng không giữ được độ chính xác: **5/10method
values đúng đầy đủ**,1phần đúng nhưng thiếu thao tác,4sai vai trò. Không đạt gate
đã khóa trước mẫu thứ hai. Giữ active/model/submission và rules production cũ.

## Trình tự và tính mù thông tin

1. Khóa mẫu A40bài development có abstract,8mỗi venue. Loại cả duplicate groups
   của pilot cũ và40bài controlled-content đã đọc, không chỉ loại ID.
2. Đọc title/abstract, tự ghi task/formalism/method và quote nguồn; khóa
   `audit/manual-gold-commit.json` trước khi mở output rules của các ID này.
3. Chạy đúng rules V2 đang khóa, không sửa; đối chiếu theo ý nghĩa thay vì chỉ
   exact string. Mẫu A dùng phát hiện lỗi và phát triển bản sửa, không dùng làm
   số đo held-out của bản sửa.
4. Khóa bản sửa method riêng và gate, rồi mới mở text mẫu B40bài disjoint.
   Đọc và khóa manual gold B trước khi chạy/xem output baseline/candidate B.
   Không sửa candidate sau khi thấy B, không mở lại vòng tune.

Mẫu B có9CAV,8ICLP,8KR,8LICS,7LPNMR. Sau loại các nhóm đã đọc, LPNMR chỉ còn
15nhóm đủ điều kiện nên chia8cho A và7cho B, tăng CAV lên9cho B. Điều chỉnh
chỉ theo số lượng metadata trước đọc text/output, không theo metric hoặc nội
dung. `plan.json` là kế hoạch đầu không đủ16LPNMR nên không tạo được mẫu;
`plan-v2.json` là kế hoạch thực thi đã khóa. Không thay bài sau khi đọc.

**Lưu ý provenance:** rules đã từng sinh output cho toàn2181development ở study
cũ. Các output theo từng ID của hai mẫu này không được mở để lấy mẫu/ghi gold;
chỉ sau gold mới chạy lại trong audit. Flag `rules_run_on_this_sample=false`
trong gold commit A nói về lượt chạy mới của audit, không khẳng định các ID
chưa từng được xử lý trong lịch sử. Blinding ở đây là thứ tự truy cập nội dung
và output, không phải chưa từng tồn tại file output.

Không dùng rating Label, prediction ranking hay active status. Source corpus
abstracts-v5 và schema cũ giữ hash. ID chỉ dùng join; không đổi splits hoặc nhãn.
Một trợ lý đọc và adjudicate, không có annotator độc lập; các số dưới đây là
đánh giá theo hướng dẫn thủ công đã ghi, không phải ground truth tuyệt đối.

## Mẫu A: abstract có chi tiết, rules vẫn bỏ sót

Manual gold A có40task items,57formalism items và32method items ở31/40bài.
Rules V2 tạo5task values,15formalism values, **0method**. Precision method là
**không xác định**, không gọi là100% chỉ vì abstain hết; method recall=0/32items,
0/31bài có mô tả.

| Trường | Đúng đầy đủ hoặc supported-extra | Đúng một phần | Sai | Trùng cách viết |
|---|---:|---:|---:|---:|
|task|0|1|3|1|
|formalism|11|4|0|0|
|method|0|0|0|0|

“Đúng một phần” bao gồm tag chung nhưng bỏ qualifier quan trọng; không gộp vào
strict recall. Supported-extra là thông tin nguồn hỗ trợ nhưng manual gold
không liệt kê hết, được ghi riêng, không tự sửa gold sau khi thấy output.

Các ví dụ bỏ sót rõ:

- **1438:** “incorporating the techniques of quantum symbolic execution”.
- **1831:** verified bit blasting + Kissat + certificate checker GratChk.
- **1543:** online monitoring kết hợp reachability analysis.
- **1784:** compositional analysis dựa access memory protocols.
- **328:** dịch annotations thành predicates/rules, rồi dựng derivation trees.
- **2945:** dùng bounded-width property để biến đổi typability sang unification.

Vì vậy không thể giải thích coverage thấp chỉ bằng abstract thiếu chi tiết.
Có9bài A không mô tả method đủ cụ thể theo quy tắc manual, nhưng phần lớn có.
Lỗi lặp lại là closed dictionary không biết tên/cách nói mới, và current-work
patterns không bao phủ nhiều mô tả ngôi thứ ba hoặc câu nối.

Các lỗi khác:

- Task **1543** bị gán reachability, thực ra đây là thành phần method của bài
  incremental verification. **1665** ở mẫu B bị gán satisfiability dù đó là
  công cụ của logic-locking method.
- **882:** satisfiability không thay thế được MaxSAT optimization.
- **1069:** hai biến thể model checking/model checking problem cùng quá chung;
  mất imperfect-information/recall qualifiers, còn bị lặp.
- Formalism tag SMT ở**1831** bỏ mất QF_BV; generic ASP ở nhiều bài bỏ extension
  có quantifier/epistemic/conditional/goal-directed, vốn là thông tin cần phân biệt.

## Bản sửa được phép thử

Không sửa `structured_extractor.py` hoặc schema/experiment cũ. Candidate riêng
`structured_method_candidate_v1.py` chỉ thêm method phrase sau connector cơ chế
như based on/using/via/rely upon, có self/current-work attribution; cho phép một
câu anaphora gần, chặn comparison/future/evaluation, không cắt chuỗi tùy độ dài.
Task/formalism giữ nguyên. Không thêm một danh sách riêng các thuật ngữ của mẫu B.

Trong mẫu A dùng phát triển, candidate có8method values:7đúng,1chỉ nói ASP quá
chung, chưa đủ hybrid/difference-constraint mechanism. Đây không phải số đo
khái quát. Đã thấy các bẫy anaphora/result/evaluation trên A và siết trước freeze;
giữ cả output thử ban đầu để kiểm tra, không ghi đè.

Revision lock:
`20f96c3ff992c737a15a120feb6aca6026ce3055610af6686af236ceb485d3ce`.
Gate trước B: strict method precision≥90%, correct-method paper recall≥50%
trong số bài manual nói rõ method, ít nhất10outputs,0foreign/comparator method
attribution errors. Cần đạt **tất cả** mới được cân nhắc quay lại ranking.

## Mẫu B: coverage tăng nhưng precision không đạt

Manual B có40task items,46formalism items và32method items ở30/40bài.
Rules cũ vẫn0method. Candidate tạo10values trên9/40bài, nhưng:

| Chỉ số method trên B | Rules cũ | Candidate |
|---|---:|---:|
|Output values|0|10|
|Đúng đầy đủ|0|5|
|Một phần: có operand nhưng mất thao tác|0|1|
|Sai vai trò|0|4|
|Strict precision|không xác định|**50.0%**|
|Strict gold-item recall|0/32|**5/32=15.6%**|
|Correct-method paper recall|0/30|**5/30=16.7%**|
|Raw paper coverage|0/40|9/40=22.5%|
|Paper coverage có method đúng|0/40|5/40=12.5%|

Đúng: **1292** bit-vector simplification, **1300** quantified-ASP transformation,
**19** declarative ASP representation of SBVR, **231** s(CASP) backend,
**1665** satisfiability/synthesis-based circuit transformation. Một số span đúng
còn dài hoặc vụng về; không coi các lỗi văn phong đó thành “sai nghĩa”.

Sai/một phần cụ thể:

| ID | Candidate trích | Đối chiếu nội dung |
|---|---|---|
|1396|in programming rules|Cụm vị trí sử dụng, không phải phương pháp formalize VCP/semantics.|
|19, output thứ hai|synthetically generated datasets…|Dữ liệu phục vụ evaluation, không phải cơ chế giải SBVR.|
|1932|crowdsourced vehicle data|Input; method là pose-graph optimization và stereo loop closure.|
|596|simple regular expressions|Đặc tả fragment/query formalism, không phải method giải boundedness.|
|1075|information coming from extension-based semantics…|Có operand đúng nhưng mất thao tác refine/modify, chỉ partial.|

Ngay cả tính cả partial thành đúng, precision chỉ6/10=60%, paper recall6/30=20%,
vẫn dưới gate. Không thấy method của bài khác/comparator bị gán nhầm trong10
values B này; nhưng đó **không chứng minh** xử lý attribution tổng quát đã tốt.
Lỗi ở đây chuyển sang role confusion, không được bỏ qua vì quote đều có thật.

Task/formalism không được sửa, và vẫn yếu trên B: task có2partial và1sai;
formalism có2đúng đầy đủ,13partial và1reference bị hiểu là framework hiện dùng
(FOL ở499 là mốc so sánh expressiveness). Đây là đánh giá strict theo độ chi
tiết cần phân biệt paper; không nói mọi tag broad đều bịa hoặc không liên quan.

## Quyết định

**Đóng hướng mở rộng bộ rules/connector này và không chạy ranking thêm.**
V2 bỏ sót nhiều nội dung có thật; nới connector tăng coverage nhưng không phân
biệt đủ method với input, evaluation material, target formalism và reference.
Đã thử đúng một sửa đổi theo lỗi A, kiểm tra trên B chưa dùng sửa, và không tune
tiếp sau khi thấy B. Không suy rằng title/abstract không có tín hiệu; cũng không
suy mọi content extractor đều vô ích. Một extractor thuộc họ khác sẽ cần một
đề xuất và kiểm tra chất lượng ngoài mẫu mới, không được dựa gate thất bại này
để quay lại train hoặc mở grid ranking.

## Evidence và giới hạn

80bài,247manual evidence spans,160baseline/candidate output records replay
khớp. Hai cohort và các duplicate groups không trùng nhau/pilot. Gold commits
được kiểm trước output access; revision source nguyên hash sau B. Adjudication
ghi từng predicted value, gold item bỏ sót, partial, sai và lý do. Exact-span
checks chỉ xác nhận nguồn, không tự chứng minh semantic correctness. Một người
review và các đơn vị concept có phần chủ quan; vì vậy báo cả partial và phép
tính nới partial. Hai cách đều không đạt gate.

Không đọc rating labels/holdout/test labels, không fit model/ranking, không
thay active, không xuất submission, không sửa rules/schema cũ. Không có chi phí
API. Không có lệnh ranking đang chờ từ audit này.

Tệp đọc kiểm: [A gold](audit/manual-gold.json), [A đối chiếu](audit/comparison.md),
[B gold](reserve/manual-gold.json), [B đối chiếu](reserve/comparison.md),
[metrics.csv](metrics.csv), [decision.json](decision.json),
[verification.json](verification.json), [completion](completion-evidence.json).
