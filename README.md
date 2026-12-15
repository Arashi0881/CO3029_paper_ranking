# CO3029 · Xếp hạng ưu tiên đọc bài báo

**[Báo cáo PDF](reports/BTL_CO3029/latex/report.pdf)** · **[Bản Word](reports/BTL_CO3029/Bao_cao_BTL_CO3029_Xep_hang_bai_bao.docx)** · **[CSV nộp](reports/BTL_CO3029/submission-active.csv)**

## Báo cáo LaTeX

PDF được biên dịch từ [mã nguồn LaTeX](reports/BTL_CO3029/latex/report.tex). Chữ, bảng và khung mã dùng đen trắng; logo trường và biểu đồ giữ màu. Mục hồ sơ thực nghiệm nội bộ trong báo cáo trỏ tới các tệp `artifacts/` đã có trong repository. Cách biên dịch nằm trong [README LaTeX](reports/BTL_CO3029/latex/README.md).

## Chạy trên macOS

Cần Git, Homebrew và quyền đọc repo private. Mở Terminal và chạy cả khối dưới đây. Git clone tải sẵn dữ liệu vào `active-inputs/`.

```sh
git clone --branch submission --single-branch https://github.com/Arashi0881/CO3029_paper_ranking.git &&
cd CO3029_paper_ranking &&
brew install uv libomp &&
uv venv --python 3.13.1 .venv-active &&
uv pip install --only-binary :all: --python .venv-active/bin/python -r reports/BTL_CO3029/requirements-active.txt &&
.venv-active/bin/python reports/BTL_CO3029/reproduce_active.py --train-model output/trained.joblib &&
.venv-active/bin/python reports/BTL_CO3029/reproduce_active.py --model output/trained.joblib --out output/refit.csv --allow-platform-drift &&
.venv-active/bin/python reports/BTL_CO3029/reproduce_active.py --model active-inputs/reference-model.joblib --out output/replayed.csv &&
.venv-active/bin/python reports/BTL_CO3029/validate_outer.py active-inputs/outer
```

**Kết quả kỳ vọng.** `output/refit.csv` là CSV từ mô hình vừa huấn luyện trên Mac. Script in số priority thay đổi so với bản active. `output/replayed.csv` được tính từ mô hình tham chiếu và phải khớp SHA-256 với CSV active. Lệnh cuối chấm lại năm fold development đã lưu và in **outer Score 0,650782**.

GitHub Actions đã xác nhận `replayed.csv` khớp từng byte trên cả Apple Silicon và Intel. Khi huấn luyện lại, cả hai máy giữ đúng tập 388 bài được chọn. Priority thay đổi ở 13 bài trên Apple Silicon và 15 bài trên Intel. [Nhật ký kiểm chứng](https://github.com/Arashi0881/CO3029_paper_ranking/actions/runs/47477696734)

## Chạy trên Windows

Cần Git, uv và quyền đọc repo private. Mở PowerShell.

```powershell
git clone --branch submission --single-branch https://github.com/Arashi0881/CO3029_paper_ranking.git
if ($LASTEXITCODE -ne 0) { throw 'Clone failed' }
Set-Location CO3029_paper_ranking
uv venv --python 3.13.1 .venv-active
if ($LASTEXITCODE -ne 0) { throw 'Environment setup failed' }
$py = '.venv-active/Scripts/python.exe'
uv pip install --only-binary :all: --python $py -r reports/BTL_CO3029/requirements-active.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
& $py reports/BTL_CO3029/reproduce_active.py --train-model output/trained.joblib
if ($LASTEXITCODE -ne 0) { throw 'Training failed' }
& $py reports/BTL_CO3029/reproduce_active.py --model output/trained.joblib --out output/refit.csv
if ($LASTEXITCODE -ne 0) { throw 'Inference failed' }
& $py reports/BTL_CO3029/validate_outer.py active-inputs/outer
```

## Phạm vi tái lập

Quy trình học lại Logistic năm lớp, ba Ridge, PCA và CatBoost từ 2.494 bài train và hai ma trận SPECTER2 đóng băng, rồi lập lại tập tham chiếu kNN. CatBoost dùng seed 261, bốn luồng CPU và 1.213 cây. Các thuật toán chạy trên CPU. Dùng đường dẫn đầu ra mới nếu chạy lại. [Mô hình và quy tắc xếp hạng](paper_priority/submission_model.py) · [Nguồn dữ liệu và phiên bản encoder](reports/BTL_CO3029/DATA-PROVENANCE.md) · [Checksum đầu vào](reports/BTL_CO3029/input-manifest.json)

Trên Windows với AMD Ryzen AI 9 HX 370 và khoảng 31,1 GiB RAM khả dụng, train và infer trên embedding lưu sẵn mất khoảng vài chục giây, tùy máy. Bước chấm lại dùng dự đoán của năm outer folds đã lưu, với Q = 0,540610 và R = 0,817411.
