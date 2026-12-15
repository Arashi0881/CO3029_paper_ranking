# Báo cáo CO3029 — bản LaTeX

Đây là bản LaTeX của báo cáo CO3029, dàn trang theo theme HCMUT. Nội dung kỹ thuật chính được giữ lại; phụ lục đối chiếu rubric đã bỏ, phần hướng dẫn tái lập vẫn còn. Chữ, bảng và khung mã dùng đen trắng; logo trường và biểu đồ giữ màu. Mục lục được tạo tự động để số trang khớp với bản PDF.

## Biên dịch

Cài TeX Live hoặc MacTeX đầy đủ, có `pdfLaTeX` và các gói LaTeX được khai báo trong `report.tex`. Mở terminal trong thư mục này và chạy hai lần:

```sh
pdflatex -interaction=nonstopmode report.tex
pdflatex -interaction=nonstopmode report.tex
```

Các file `hcmut-report.cls`, logo trong `graphics/` và ba hình trong `figures/` được lưu cùng báo cáo để biên dịch độc lập với thư mục theme ban đầu.

`convert_report.py` ghi lại phép chuyển từ DOCX sang LaTeX, gồm định dạng đen trắng, bỏ phụ lục rubric và nhóm hồ sơ thực nghiệm nội bộ trong repository. Để tạo lại `report.tex`, cần Python có `python-docx` và DOCX nguồn trong `reports/BTL_CO3029/`. Để biên dịch hoặc chỉnh sửa trực tiếp báo cáo LaTeX, không cần chạy script chuyển đổi.
