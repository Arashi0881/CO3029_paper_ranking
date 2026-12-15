from __future__ import annotations

import re
import shutil
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.table import Table


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
SOURCE = REPO / "reports" / "BTL_CO3029" / "Bao_cao_BTL_CO3029_Xep_hang_bai_bao.docx"
TEMPLATE = Path(r"D:\Code\odometry\path-planning")
FIGURES = ROOT / "figures"
GRAPHICS = ROOT / "graphics"

# These are direct LaTeX transcriptions of the eight native Word equations.
EQUATIONS = [
    r"g_r=\frac{y_r-1}{4},\qquad w_r=\frac{1}{\log_2(r+1)}",
    r"Q=\frac{\sum_{r=1}^{m}w_rg_r}{\sum_{r=1}^{m}w_r}",
    r"R=\frac{|\{i\text{ được chọn và }y_i>1\}|}{|\{i\text{ trong batch và }y_i>1\}|}",
    r"\operatorname{Score}=\frac{2QR}{Q+R}",
    r"\operatorname{mix}(a,b,w)=1+4\times\left[wP(a)+(1-w)P(b)\right]",
    r"M=\operatorname{mix}(L,R,0.75);\qquad B=\operatorname{mix}(E,M,0.50)",
    r"C=\operatorname{mix}(\operatorname{Cat},B,0.25);\qquad F=\operatorname{mix}(TA,C,0.20)",
    r"I=\operatorname{mix}(\operatorname{kNN},F,0.10)",
]


def tex_escape(text: str) -> str:
    text = re.sub(r"√\s*([0-9]+)", lambda m: r"$\sqrt{" + m.group(1) + r"}$", text)
    protected: list[str] = []

    def protect(match):
        token = match.group(0)
        trailing = ""
        if token.startswith("http"):
            while token and token[-1] in ".,;:)":
                trailing = token[-1] + trailing
                token = token[:-1]
            replacement = r"\url{" + token + "}" + tex_escape(trailing) if trailing else r"\url{" + token + "}"
        elif re.fullmatch(r"[0-9a-fA-F]{40,}", token):
            replacement = r"\texttt{" + r"\hspace{0pt}".join(token[i:i + 8] for i in range(0, len(token), 8)) + "}"
        else:
            replacement = r"\path{" + token + "}"
        protected.append(replacement)
        return f"@@TEXPROTECTED{len(protected)-1}@@"

    text = re.sub(r"https?://[^\s]+|(?<!\S)(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.[A-Za-z0-9]+(?!\S)|(?<!\S)[0-9a-fA-F]{40,}(?=[.,;:]?(?:\s|$))", protect, text)
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "×": r"\ensuremath{\times}",
        "–": "--",
        "−": "-",
        "“": "``",
        "”": "''",
    }
    escaped = "".join(replacements.get(ch, ch) for ch in text)
    for i, value in enumerate(protected):
        escaped = escaped.replace(f"@@TEXPROTECTED{i}@@", value)
    return escaped


def run_text(run) -> str:
    chunks = []
    for child in run:
        if child.tag == qn("w:t"):
            chunks.append(tex_escape(child.text or ""))
        elif child.tag == qn("w:tab"):
            chunks.append(r"\quad ")
        elif child.tag == qn("w:br"):
            chunks.append(r"\\")
    value = "".join(chunks)
    props = run.find(qn("w:rPr"))
    if props is None:
        return value
    if props.find(qn("w:b")) is not None:
        value = rf"\textbf{{{value}}}"
    if props.find(qn("w:i")) is not None:
        value = rf"\textit{{{value}}}"
    if props.find(qn("w:u")) is not None:
        value = rf"\underline{{{value}}}"
    vert = props.find(qn("w:vertAlign"))
    if vert is not None and vert.get(qn("w:val")) == "superscript":
        value = rf"\textsuperscript{{{value}}}"
    elif vert is not None and vert.get(qn("w:val")) == "subscript":
        value = rf"\textsubscript{{{value}}}"
    return value


def paragraph_text(node, doc) -> str:
    chunks = []
    for child in node:
        if child.tag == qn("w:r"):
            chunks.append(run_text(child))
        elif child.tag == qn("w:hyperlink"):
            label = "".join(run_text(r) for r in child.findall(qn("w:r")))
            rid = child.get(qn("r:id"))
            target = doc.part.rels[rid].target_ref if rid and rid in doc.part.rels else ""
            chunks.append(rf"\href{{{tex_escape(target)}}}{{{label}}}" if target else label)
        elif child.tag == qn("m:oMathPara") or child.tag == qn("m:oMath"):
            chunks.append("@@DISPLAY_EQUATION@@")
    return "".join(chunks).strip()


def paragraph_style(node, doc) -> str:
    p = Paragraph(node, doc)
    return p.style.name if p.style is not None else "Normal"


def numbering_kind(node, doc) -> str | None:
    num_pr = node.find("w:pPr/w:numPr", namespaces=node.nsmap)
    if num_pr is None:
        return None
    num_id_el = num_pr.find("w:numId", namespaces=node.nsmap)
    ilvl_el = num_pr.find("w:ilvl", namespaces=node.nsmap)
    if num_id_el is None:
        return None
    num_id = num_id_el.get(qn("w:val"))
    level = int(ilvl_el.get(qn("w:val"), "0")) if ilvl_el is not None else 0
    numbering = doc.part.numbering_part.element
    num = next((n for n in numbering.findall(qn("w:num")) if n.get(qn("w:numId")) == num_id), None)
    if num is None:
        return "itemize"
    abstract_id = num.find(qn("w:abstractNumId")).get(qn("w:val"))
    abstract = next((a for a in numbering.findall(qn("w:abstractNum")) if a.get(qn("w:abstractNumId")) == abstract_id), None)
    if abstract is None:
        return "itemize"
    levels = abstract.findall(qn("w:lvl"))
    lvl = next((x for x in levels if int(x.get(qn("w:ilvl"), "0")) == level), levels[0] if levels else None)
    fmt = lvl.find(qn("w:numFmt")).get(qn("w:val")) if lvl is not None and lvl.find(qn("w:numFmt")) is not None else "bullet"
    return "enumerate" if fmt in {"decimal", "lowerLetter", "upperLetter", "lowerRoman", "upperRoman"} else "itemize"


def caption_info(text: str) -> tuple[str, str] | None:
    match = re.match(r"^(Bảng|Hình)\s+([A-Z]?\d+\.\d+)\s+(.*)$", text, flags=re.S)
    return (match.group(1), match.group(2) + " " + match.group(3)) if match else None


def table_tex(table, caption: str | None, doc) -> str:
    rows = [[cell for cell in row.cells] for row in table.rows]
    cols = len(table.columns)
    if not rows or not cols:
        return ""
    # Allocate a little extra width to columns containing longer source text.
    maxima = []
    for col in range(cols):
        lengths = [len(row[col].text.strip()) for row in rows if col < len(row)]
        maxima.append(max(8, max(lengths, default=8)))
    weights = [max(0.16, min(0.44, 0.20 + 0.80 * n / max(maxima))) for n in maxima]
    total = sum(weights)
    widths = [0.94 * w / total for w in weights]
    spec = "".join(r">{\raggedright\arraybackslash}p{" + f"{w:.4f}" + r"\linewidth}" for w in widths)
    out = [r"\par\smallskip"]
    if caption:
        out.append(r"\begin{center}\small\textbf{" + caption + r"}\end{center}")
    out += [r"\begingroup\small\setlength{\tabcolsep}{2pt}\renewcommand{\arraystretch}{1.18}",
            rf"\begin{{longtable}}{{@{{}}{spec}@{{}}}}"]
    for i, row in enumerate(rows):
        cells = []
        for c in range(cols):
            cell = row[c] if c < len(row) else None
            paras = [paragraph_text(p._p, doc) for p in cell.paragraphs] if cell else [""]
            value = r"\newline ".join(x for x in paras if x)
            if i == 0:
                value = r"\color{black}\textbf{" + value + "}"
            cells.append(value)
        out.append("")
        out.append(" & ".join(cells) + r" \\")
        if i == 0:
            out.append(r"\endfirsthead")
            out.append(" & ".join(cells) + r" \\")
            out.append(r"\endhead")
        elif i == len(rows) - 1:
            pass
        else:
            out.append(r"\addlinespace[2pt]")
    out += [r"\end{longtable}\endgroup\par\smallskip"]
    return "\n".join(out)


def write_tex() -> None:
    doc = Document(SOURCE)
    ROOT.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(exist_ok=True)
    GRAPHICS.mkdir(exist_ok=True)
    if not (ROOT / "hcmut-report.cls").exists():
        shutil.copy2(TEMPLATE / "hcmut-report.cls", ROOT / "hcmut-report.cls")
    if not (GRAPHICS / "hcmut.png").exists():
        shutil.copy2(TEMPLATE / "graphics" / "hcmut.png", GRAPHICS / "hcmut.png")

    image_names: dict[str, str] = {}
    image_index = 0
    for rel_id, rel in doc.part.rels.items():
        if "image" not in rel.reltype:
            continue
        image_index += 1
        ext = Path(rel.target_ref).suffix or ".png"
        name = f"figure-{image_index}{ext}"
        (FIGURES / name).write_bytes(rel.target_part.blob)
        image_names[rel_id] = name

    body = list(doc.element.body.iterchildren())
    # Word's static TOC is replaced with a generated TOC so page numbers match the PDF.
    start = next(i for i, n in enumerate(body) if n.tag == qn("w:p") and "TÓM TẮT" in Paragraph(n, doc).text and paragraph_style(n, doc) == "Front Heading")
    eq_index = 0
    list_kind = None
    pending_table_caption = None
    figure_waiting_caption = False
    output = []

    def close_list():
        nonlocal list_kind
        if list_kind:
            output.append(rf"\end{{{list_kind}}}")
            list_kind = None

    def formatted_caption(text: str) -> str:
        info = caption_info(text)
        if not info:
            return tex_escape(text)
        kind, rest = info
        prefix = f"{kind} {rest.split(' ', 1)[0]}"
        tail = rest[len(prefix) - len(kind) - 1:]
        return r"\textbf{" + tex_escape(prefix) + "} " + tex_escape(tail.strip())

    for idx in range(start, len(body)):
        node = body[idx]
        if node.tag == qn("w:tbl"):
            close_list()
            output.append(table_tex(Table(node, doc), pending_table_caption, doc))
            pending_table_caption = None
            continue
        if node.tag != qn("w:p"):
            continue
        style = paragraph_style(node, doc)
        p = Paragraph(node, doc)
        raw_text = p.text.strip()
        has_image = bool(node.xpath(".//w:drawing"))
        has_equation = bool(node.xpath(".//m:oMath"))
        if style in {"toc 1", "toc 2", "TOC 1", "TOC 2"}:
            continue

        if style == "Caption" and raw_text:
            close_list()
            cap = caption_info(raw_text)
            if cap and cap[0] == "Bảng":
                pending_table_caption = formatted_caption(raw_text)
                continue
            if cap and cap[0] == "Hình" and figure_waiting_caption:
                output.append(r"\caption*{" + formatted_caption(raw_text) + "}")
                output.append(r"\end{figure}")
                figure_waiting_caption = False
                continue
            output.append(r"\begin{quote}\small\itshape " + paragraph_text(node, doc) + r"\end{quote}")
            continue

        if has_image:
            close_list()
            rid = node.xpath(".//a:blip/@r:embed")[0]
            name = image_names[rid]
            output.append(r"\begin{figure}[H]\centering\includegraphics[width=0.94\linewidth]{figures/" + name + "}")
            figure_waiting_caption = True
            continue

        if has_equation:
            close_list()
            formula_nodes = node.xpath(".//m:oMathPara") or node.xpath(".//m:oMath")
            for _ in formula_nodes:
                if eq_index >= len(EQUATIONS):
                    raise ValueError("More source equations than mapped equations")
                output.append(r"\[\displaystyle " + EQUATIONS[eq_index] + r"\]")
                eq_index += 1
            continue

        if not raw_text:
            continue
        if figure_waiting_caption:
            output.append(r"\end{figure}")
            figure_waiting_caption = False

        if style == "Report Code":
            close_list()
            code = "\n".join(run.text for run in p.runs)
            output.append(r"\begin{lstlisting}" + "\n" + code + "\n" + r"\end{lstlisting}")
            continue

        kind = None if style in {"Heading 1", "Heading 2", "Front Heading"} else numbering_kind(node, doc)
        if kind:
            if list_kind != kind:
                close_list()
                output.append(rf"\begin{{{kind}}}[leftmargin=*,itemsep=2pt,topsep=3pt]")
                list_kind = kind
            output.append(r"\item " + paragraph_text(node, doc))
            continue
        close_list()
        text = paragraph_text(node, doc)
        if style == "Heading 1":
            if text == "BÀI TOÁN VÀ NHU CẦU CỦA NGƯỜI ĐỌC":
                output.append(r"\clearpage\pagenumbering{arabic}\setcounter{page}{1}")
            output.append(r"\clearpage\section{" + text + "}")
        elif style == "Heading 2":
            if re.match(r"^B\.\d+\s", raw_text):
                output.append(r"\subsection*{" + text + r"}\addcontentsline{toc}{subsection}{" + text + "}")
            else:
                output.append(r"\subsection{" + text + "}")
        elif style == "Front Heading":
            output.append(r"\clearpage\section*{" + text + r"}\addcontentsline{toc}{section}{" + text + "}")
        else:
            output.append(text + "\n")

    close_list()
    if figure_waiting_caption:
        output.append(r"\end{figure}")
    if eq_index != len(EQUATIONS):
        raise ValueError(f"Mapped {eq_index} of {len(EQUATIONS)} equations")

    preamble = r"""% Source: unchanged content from Bao_cao_BTL_CO3029_Xep_hang_bai_bao.docx
\documentclass[oneside,final]{hcmut-report}
\usepackage{tikz}
\usepackage{listings}
\usepackage{textcomp}
\usepackage{array,longtable,multicol,multirow,siunitx,tabularx}
\usepackage{enumitem}
\usepackage{caption,float}
\usepackage[table]{xcolor}
\usepackage[export]{adjustbox}
\usepackage{pdflscape}
\usepackage{needspace}
\usepackage[nameinlink]{cleveref}
\usepackage{titlesec}
\usepackage{xurl}
\usetikzlibrary{positioning}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\hypersetup{colorlinks=true,linkcolor=black,citecolor=black,urlcolor=black}
\setlength{\emergencystretch}{3em}
\setlength{\headheight}{36pt}
\setlength{\LTleft}{0pt}
\setlength{\LTright}{0pt}
\AtBeginDocument{%
  \crefname{section}{mục}{các mục}\Crefname{section}{Mục}{Các mục}%
  \crefname{subsection}{mục}{các mục}\Crefname{subsection}{Mục}{Các mục}%
  \crefname{figure}{hình}{các hình}\Crefname{figure}{Hình}{Các hình}%
  \crefname{table}{bảng}{các bảng}\Crefname{table}{Bảng}{Các bảng}%
  \crefname{equation}{công thức}{các công thức}\Crefname{equation}{Công thức}{Các công thức}%
}
\addto\captionsenglish{%
  \renewcommand{\figurename}{Hình}%
  \renewcommand{\tablename}{Bảng}%
  \renewcommand{\contentsname}{Mục lục}%
  \renewcommand{\listfigurename}{Danh sách hình}%
  \renewcommand{\listtablename}{Danh sách bảng}%
  \renewcommand{\refname}{Tài liệu tham khảo}%
  \renewcommand{\appendixname}{Phụ lục}%
}
\titleformat{\section}{\Large\bfseries\color{black}}{\thesection}{0.8em}{}
\titleformat{\subsection}{\large\bfseries\color{black}}{\thesubsection}{0.8em}{}
\lstset{basicstyle=\small\ttfamily,breaklines=true,columns=fullflexible,frame=single,backgroundcolor=\color{white},rulecolor=\color{black},xleftmargin=0.5em,framexleftmargin=0.3em,aboveskip=6pt,belowskip=8pt}
\makeatletter
\renewcommand{\@upperuniname}{ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH}
\renewcommand{\@uniname}{Trường Đại học Bách khoa}
\renewcommand{\@deptname}{Khoa Khoa học và Kỹ thuật Máy tính}
\newcommand{\@upperdeptname}{KHOA KHOA HỌC VÀ KỸ THUẬT MÁY TÍNH}
\renewcommand{\@reportplace}{Tháng 12 năm 2026}
\renewcommand{\@pnumwidth}{3em}
\renewcommand{\@tocrmarg}{4em}
\renewcommand{\coverpage}{%
  \pagestyle{empty}\vspace*{-3\baselineskip}
  \begin{center}
    {\large \@upperuniname}\\[1em]
    {\large TRƯỜNG ĐẠI HỌC BÁCH KHOA}\\[1em]
    {\large \@upperdeptname}
    \vfill\includegraphics[scale=0.4]{graphics/hcmut.png}\vfill
    \bfseries
    \begin{tabular}{c}
      \Large MÔN KHAI PHÁ DỮ LIỆU CO3029\\[0.8em]
      \midrule\\[0.8em]
      \Large BÁO CÁO BÀI TẬP LỚN\\[0.6em]
      \Huge\parbox[c]{0.85\linewidth}{\centering HỆ THỐNG XẾP HẠNG / ƯU TIÊN ĐỌC BÀI BÁO KHOA HỌC}\\[0.5em]
    \end{tabular}
    \vfill\mdseries
    \begin{tabular}{rl}
      Giảng viên & Vũ Ngọc Tú\\
      Lớp & A01\\
      Tên đội Kaggle & Huy Vu\\
      Sinh viên và MSSV & Đinh Nguyên Huy Vũ -- 2353339
    \end{tabular}
    \vspace{0.7em}
    \begin{minipage}{0.9\linewidth}\centering\small
      \textbf{Mã nguồn và hướng dẫn tái lập}\\
      \url{https://github.com/Arashi0881/CO3029_paper_ranking}
    \end{minipage}
    \vfill Tháng 12 năm 2026
  \end{center}\clearpage\pagestyle{fancy}}
\makeatother
\coursename{MÔN KHAI PHÁ DỮ LIỆU CO3029}
\reporttype{BÁO CÁO BÀI TẬP LỚN}
\title{HỆ THỐNG XẾP HẠNG / ƯU TIÊN ĐỌC BÀI BÁO KHOA HỌC}
\begin{document}
\coverpage
\pagenumbering{roman}\setcounter{page}{1}
\tableofcontents
"""
    tex = preamble + "\n".join(output) + "\n\\end{document}\n"
    appendix_a_marker = r"\clearpage\section*{PHỤ LỤC A THÔNG TIN BẢN NỘP VÀ ĐÓNG GÓP}"
    appendix_b_marker = r"\clearpage\section*{PHỤ LỤC B HƯỚNG DẪN TÁI LẬP VÀ TRUY VẾT}"
    a_start = tex.index(appendix_a_marker)
    b_start = tex.index(appendix_b_marker, a_start)
    tex = tex[:a_start] + tex[b_start:]
    for old, new in (
        ("PHỤ LỤC B HƯỚNG DẪN TÁI LẬP VÀ TRUY VẾT", "PHỤ LỤC A HƯỚNG DẪN TÁI LẬP VÀ TRUY VẾT"),
        ("PHỤ LỤC C ĐỐI CHIẾU RUBRIC VỚI NỘI DUNG", "PHỤ LỤC B ĐỐI CHIẾU RUBRIC VỚI NỘI DUNG"),
        ("Bảng B.1", "Bảng A.1"),
        ("B.1 ", "A.1 "),
        ("B.2 ", "A.2 "),
        ("B.3 ", "A.3 "),
        ("Phụ lục B", "Phụ lục A"),
        ("Phụ lục C", "Phụ lục B"),
    ):
        tex = tex.replace(old, new)
    rubric_appendix_marker = r"\clearpage\section*{PHỤ LỤC B ĐỐI CHIẾU RUBRIC VỚI NỘI DUNG}"
    rubric_start = tex.index(rubric_appendix_marker)
    document_end = tex.rindex(r"\end{document}")
    tex = tex[:rubric_start] + tex[document_end:]
    internal_records = (
        r"\par\bigskip\noindent\textbf{HỒ SƠ THỰC NGHIỆM NỘI BỘ TRONG REPOSITORY}\par"
        "\n"
        r"Các mục [8]--[18] là hồ sơ do nhóm tự lập và được lưu trong repository \texttt{CO3029\_paper\_ranking}. Đường dẫn được tính từ thư mục gốc repo; các hồ sơ này phục vụ truy vết thiết kế, dữ liệu và kết quả, không phải nguồn độc lập."
        "\n\\par\\smallskip\n\n"
    )
    marker = "[8] Hồ sơ priority policy audit."
    if marker not in tex:
        raise ValueError("Internal experiment records heading could not be placed")
    tex = tex.replace(marker, internal_records + marker, 1)
    (ROOT / "report.tex").write_text(tex, encoding="utf-8")
    print(f"Wrote {ROOT / 'report.tex'}; paragraphs={len(doc.paragraphs)}, tables={len(doc.tables)}, figures={len(image_names)}, equations={eq_index}")


if __name__ == "__main__":
    write_tex()
