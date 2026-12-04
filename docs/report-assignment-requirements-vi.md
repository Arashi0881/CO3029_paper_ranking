# Đối chiếu Assignment Rules với báo cáo BTL

Nhận ngày **29/11/2026** từ văn bản người dùng cung cấp. Đây là checklist để
chuẩn bị bản nộp, không phải bảng rubric do nhóm tự đặt. Bản Rules đầu nằm tại
[assignment-rules.txt](../artifacts/report-preparation-v2-btl/assignment-rules.txt).
Bản đầy đủ người dùng gửi tiếp cùng ngày bổ sung rubric chính thức và các band
thứ hạng dưới đây; file v2 vẫn bảo toàn đúng bản nhận trước, không thay nội dung.

## Những yêu cầu đã xác nhận

| Yêu cầu của đề | Cách đáp ứng trong bản nộp | Tình trạng chuẩn bị |
|---|---|---|
| Tối đa 5 thành viên; mỗi sinh viên chỉ thuộc một đội | Ghi tên đội Kaggle, họ tên/MSSV, đóng góp từng người | Chờ thông tin nhóm |
| Ít nhất một phương pháp đã học làm nền tảng thực chất | Giải thích Logistic classification và Ridge regression trong active, từ output head đến priority | Đã có thiết kế và số liệu; cần viết thành phần phương pháp |
| Một priority số hữu hạn cho mỗi test ID, đúng 596 ID, cột id,priority | Giữ nguyên CSV active và kiểm tra schema/coverage | Pack v1 đã kiểm tra 596 dòng; không tự chọn final trên Kaggle |
| GitHub chứa code tạo submission | Ghi URL, commit cuối; nếu private thì cấp quyền cho tuvn@hcmut.edu.vn | Chưa xác nhận URL/commit bản nộp và quyền truy cập |
| Báo cáo ghi URL, commit, team name, submission identifier(s) | Trang thông tin bản nộp và phụ lục tái lập | Chờ điền và đối chiếu thông tin thực tế |
| Bảo toàn đúng CSV đã nộp | Lưu file và SHA256, gắn submission ID tương ứng | Có bản sao active; cần gắn ID Kaggle cuối |
| README có input, nguồn, chuẩn bị dữ liệu | Nêu corpus v5, nguồn abstract và pretrained model | Chưa kiểm tra đầy đủ README bản nộp |
| README có môi trường, phiên bản dependency, seeds | Hướng dẫn cài đặt và cấu hình tái lập | Cần chốt manifest của bản nộp |
| README có notebook/lệnh train và tạo priority | Chỉ rõ recipe active cùng artifacts cần tải, đường dẫn tương đối | Cần kiểm tra lệnh tái lập cuối; không coi snapshot là đã replay sạch |
| README có validation, kết quả kỳ vọng, hardware/runtime và giới hạn | Tách outer/CV/panel và Public, ghi thông số từ bằng chứng | Có số liệu nguồn; cần hoàn thiện hướng dẫn chạy |
| Nối domain → data analysis → insights → choices → implementation → evaluation → conclusions | Mỗi quyết định lớn có phát hiện dữ liệu hoặc thực nghiệm hỗ trợ | Đã điều chỉnh khung báo cáo theo mạch này |
| So sánh cùng partitions và scoring rules; xử lý duplicates/related papers | Mô tả group splits và preprocessing train-only | Có protocol; phải nêu giới hạn development dùng nhiều lần |
| Có component scores và representative failures | Q/R/Score, ablation toàn hệ, ca lỗi có đối chứng | Có báo cáo nguồn; chọn bảng/ca đại diện cho phần chính |
| Công bố external data/model/code và giải thích vai trò | Trích nguồn và phiên bản; tách retrieval dữ liệu khỏi feature | Cần hoàn thiện danh mục tham khảo và ghi công |
| Công bố mọi sử dụng metadata test không giám sát | Liệt kê chính xác preprocessing/percentile theo batch và các bước khác nếu có | Cần kiểm kê; không mặc định mọi bước đều train-only |
| Nộp đúng hạn và chọn final submission(s) được phép | Đối chiếu thông báo Kaggle/LMS | Chưa có hạn và submission ID cuối trong tài liệu này |

## Rubric chính thức: R trên 10 điểm

| Tiêu chí | Điểm tối đa | Bằng chứng cần chuẩn bị |
|---|---:|---|
| Presentation and clarity | 1,0 | Cấu trúc mạch lạc, thuật ngữ chính xác, hình/bảng dễ đọc, trích dẫn phù hợp |
| Problem formulation and domain understanding | 1,5 | Stakeholder, nhu cầu đọc, input/output, ràng buộc; relevance/coverage và metric gắn mục tiêu thực tế |
| Data analysis | 1,5 | Phân phối, missing, duplicates, imbalance, metadata/text và các quan hệ liên quan; giải thích cleaning/representation |
| Insights from domain and data analysis | 1,5 | Phát hiện cụ thể có bằng chứng; phân biệt quan sát và giả định; liên hệ với kỳ vọng kiểm tra được và lựa chọn thiết kế |
| Solution design and implementation | 2,0 | Lý do chọn phương pháp, liên hệ insights, cách tạo priority, preprocessing/feature/setting, phương pháp trong môn và GitHub tái lập được |
| Method evaluation, error analysis, and fairness | 2,0 | Validation hợp lý, metric, baseline cùng điều kiện, Q/R, lỗi ranking/ca đại diện, leakage, sampling bias, leaderboard overfitting và variability/uncertainty |
| Conclusions and general insights | 0,5 | Tổng hợp theo bằng chứng, liên hệ nhu cầu, giới hạn, điều có thể khái quát và hướng tiếp |

Tổng 10 điểm. Domain + data + insights = 4,5; design + evaluation = 4,0.
Đây là trọng số tiêu chí, không phải phân bổ trang bắt buộc. Một bảng điểm hay
danh sách thuật toán chưa đủ cho điểm insights: phải giải thích phát hiện đã
dẫn đến quyết định nào và kiểm tra bằng cách nào.

## Quy đổi thứ hạng thành L

| Vị trí giữa các đội hợp lệ | L |
|---|---:|
| Top 10% | 10,0 |
| Trên 10% đến 20% | 9,5 |
| Trên 20% đến 30% | 9,0 |
| Trên 30% đến 40% | 8,75 |
| Trên 40% đến 50% | 8,5 |
| Trên 50% đến 60% | 8,25 |
| Trên 60% đến 70% | 8,0 |
| Trên 70% đến 80% | 7,75 |
| Trên 80% đến 90% | 7,5 |
| Trên 90% đến 100% | 7,0 |

Rules có thêm dòng: **nếu Public score thấp hơn Public score của baseline:
6,5**. Cần đối chiếu baseline chính thức của giảng viên, điểm của baseline và
submission áp dụng; active nội bộ không mặc định là baseline này. Không đổi
điều kiện thành Private thấp hơn baseline hoặc Public bằng baseline. Nếu cần
xử lý trường hợp chọn nhiều submission với Public khác nhau, phải dựa vào giải
thích của giảng viên; văn bản này không chỉ rõ trường hợp đó.

Với N đội hợp lệ, các cutoff phần trăm dùng ceil và lấy band đầu tiên chứa
thứ hạng. Bằng underlying Private score dùng vị trí tốt nhất của nhóm tie;
chỉ bằng số hiển thị đã làm tròn chưa đủ xác nhận. Bản nộp thiếu/không hợp lệ
hoặc vi phạm liêm chính không được bảo đảm mức sàn theo bảng.

## Điểm BTL và thông tin còn thiếu

Điểm BTL **A = 0,60L + 0,40R**; L là điểm quy đổi từ vị trí Private cuối giữa
các đội hợp lệ, R là điểm báo cáo. Raw Score không phải L; Public không quyết
định band Private nhưng có điều kiện baseline riêng ở trên. Điểm BTL làm tròn
về bội số 0,5 gần nhất. Chưa có Private cuối, N đội hợp lệ hoặc thứ hạng cuối
nên không tính điểm BTL dự kiến từ Public hiện tại.

Đã đủ rubric và bảng band. Còn thiếu thông tin nhóm, URL/commit/submission ID
cuối, baseline Public chính thức, hạn nộp và mẫu/giới hạn trang nếu môn có quy định.

Văn bản Assignment Rules mô tả priority scale tùy ý và evaluator dùng thứ tự.
Đoạn này không nói rõ điều kiện priority > 0 hoặc hành vi nhóm zero. Báo cáo
phải tiếp tục dẫn Evaluation đã đối chiếu khi mô tả local top65%; không coi
đoạn Rules này là mã scorer chính thức hay bằng chứng mới về hành vi zero.

## Phạm vi và tính trung thực của báo cáo

Giữ active cũ theo yêu cầu người dùng. CE adapter có Public cao hơn được báo
cáo riêng, không đổi tên thành active và không gán điểm outer cho phép tổng
hợp test năm model chưa được đánh giá tương ứng. Private hiện chưa biết.

Phân biệt kết quả tái lập local, điểm Public người dùng báo, và kết quả Private
cuối cùng. Development đã dùng qua nhiều nghiên cứu là exploratory; Public
tuning lặp lại không phải bằng chứng generalization độc lập. Không gọi 313 bài
đã từng được dùng trong lịch sử là holdout cuối còn nguyên vẹn.

Không cần hidden test labels để tái lập priority. Theo đề, không được tìm nhãn
ẩn, dựng answer key test thủ công, khôi phục phân nhóm Public/Private hoặc suy
nhãn từng bài từ feedback. Chỉ dùng dữ liệu và artifacts hợp lệ khi chuẩn bị
bản nộp. Không trao đổi implementation, CSV hoặc complete solution với đội khác.

## Việc cần làm trước khi nộp

1. Bổ sung thông tin nhóm, phân công thực tế và mẫu định dạng nếu có thêm.
2. Viết phần chính theo khung; chọn các bảng và ví dụ giải thích quyết định.
3. Chốt GitHub và recipe tạo đúng CSV active; kiểm tra khả năng tái lập từ
   dữ liệu/model công khai hoặc artifacts được cung cấp, kể cả đường dẫn máy cũ.
4. Đối chiếu README, references, dependency/seeds và hardware/runtime.
5. Gắn commit cuối, submission ID và exact CSV; xác nhận lựa chọn final trên
   Kaggle theo quyết định người dùng và hạn thực tế.

Các bước trên là danh sách chuẩn bị, chưa phải xác nhận đã hoàn thành việc nộp.
