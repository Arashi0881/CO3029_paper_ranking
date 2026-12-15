# Báo cáo CO3029 — bản LaTeX

Đây là bản dàn trang LaTeX theo theme HCMUT trong `D:\Code\odometry\path-planning`. Nội dung báo cáo được chuyển từ bản Word hiện tại; không biên tập lại phần nội dung. Mục lục được tạo tự động để số trang khớp với bản PDF.

## Biên dịch

Cài TeX Live hoặc MacTeX đầy đủ, có `pdfLaTeX` và các gói LaTeX được khai báo trong `report.tex`. Mở terminal trong thư mục này và chạy hai lần:

```sh
pdflatex -interaction=nonstopmode report.tex
pdflatex -interaction=nonstopmode report.tex
```

Các file `hcmut-report.cls`, logo trong `graphics/` và ba hình trong `figures/` là tài nguyên cần thiết của theme và báo cáo.

`convert_report.py` ghi lại phép chuyển từ DOCX sang LaTeX. Muốn tạo lại `report.tex` bằng script này cần Python có `python-docx` và bản DOCX nguồn ở thư mục cha. Các tài nguyên theme đã nằm trong thư mục này. Để biên dịch hoặc chỉnh sửa trực tiếp báo cáo LaTeX, không cần chạy script chuyển đổi.
