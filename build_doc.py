"""Build the two practice documents from screenshots.

Practice 1: Q1-Q5  -> docs/Practice_1_Python_for_Problem_Solving.docx
Practice 2: Q6-Q9  -> docs/Practice_2_Python_for_Problem_Solving.docx
Both use the same white MRTC front-page template; only the questions
inside differ.
"""
import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
DOCS = os.path.join(BASE, "docs")

REPO_URL = "https://github.com/nadirrrr070324/python-for-problem-solving"

# (question no, heading, aim, file, sample input, result)
QUESTIONS = [
    (1, "Basic arithmetic operations using a calculator",
     "Perform addition, subtraction, multiplication and division on two numbers.",
     "q1_basic_calculator.py", "20, 10",
     "Addition: 30.0, Subtraction: 10.0, Multiplication: 200.0, Division: 2.0"),
    (2, "Grade classification based on marks",
     "Classify a student's grade from marks out of 100 using conditional statements.",
     "q2_grade_classification.py", "85",
     "Grade: A"),
    (3, "Even or odd",
     "Check whether a given number is even or odd.",
     "q3_even_or_odd.py", "17",
     "17 is Odd"),
    (4, "Multiplication table",
     "Print the multiplication table of a given number (1 to 10).",
     "q4_multiplication_table.py", "7",
     "7 x 1 = 7 ... 7 x 10 = 70"),
    (5, "Sum of n natural numbers",
     "Find the sum of the first n natural numbers using a loop.",
     "q5_sum_of_n_natural_numbers.py", "10",
     "Sum of first 10 natural numbers = 55"),
    (6, "Celsius to Fahrenheit (function)",
     "Convert temperature from Celsius to Fahrenheit using a function.",
     "q6_celsius_to_fahrenheit.py", "37",
     "37.0 Celsius = 98.6 Fahrenheit"),
    (7, "Largest among three numbers (function)",
     "Find the largest of three numbers using a function.",
     "q7_largest_among_three.py", "10, 25, 7",
     "Largest number is: 25.0"),
    (8, "Simple interest (function)",
     "Calculate simple interest using a function: SI = P x R x T / 100.",
     "q8_simple_interest.py", "10000, 5, 2",
     "Simple Interest = 1000.0"),
    (9, "Menu-driven calculator (functions + conditionals)",
     "Menu-driven calculator using functions and conditional statements.",
     "q9_menu_driven_calculator.py", "Choice 1, 15, 25, then 5 (Exit)",
     "Result: 40.0"),
]


def add_hyperlink(paragraph, url, text):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    r_pr.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(underline)
    new_run.append(r_pr)
    new_run.append(OxmlElement("w:t"))
    new_run[-1].text = text
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink


def make_banner():
    """Recreate the MRTC header banner on a WHITE background (front page).
    Logos are the user's own mrtc_logos.jpg (from their FINAL.docx):
    university logo on the left, MRTC seal on the right, centre text as
    in the template screenshot."""
    from PIL import Image, ImageDraw, ImageFont
    path = os.path.join(SHOTS, "mrtc_banner.png")
    img = Image.new("RGB", (1800, 430), "white")
    d = ImageDraw.Draw(img)
    def font(name, size):
        try:
            return ImageFont.truetype("C:/Windows/Fonts/" + name, size)
        except Exception:
            return ImageFont.load_default()
    logos = Image.open(os.path.join(SHOTS, "mrtc_logos.jpg")).convert("RGB")
    lw, lh = logos.size
    left = logos.crop((0, 0, 155, lh)).resize((335, 385))
    right = logos.crop((148, 0, lw, lh)).resize((330, 385))
    rd = ImageDraw.Draw(right)
    rd.rectangle([0, 300, 28, 365], fill="white")
    img.paste(left, (15, 15))
    img.paste(right, (1800 - 345, 15))
    purple = (112, 48, 154)
    cx0, cx1 = 370, 1430
    lines = [
        ("MALLA REDDY TECHNICAL CAMPUS", font("arialbd.ttf", 52), purple, 30),
        ("A Constituent Unit of MALLA REDDY VISHWAVIDYAPEETH", font("arialbd.ttf", 30), "black", 105),
        ("(Deemed to be University)", font("ariali.ttf", 32), "black", 150),
        ("Approved by UGC & AICTE New Delhi", font("arialbd.ttf", 30), "black", 200),
        ("Maisammaguda, Medchal (Dist), Hyderabad - 500100, Telangana", font("arialbd.ttf", 27), "black", 246),
    ]
    for text, fnt, color, y in lines:
        w = d.textlength(text, font=fnt)
        d.text((cx0 + (cx1 - cx0 - w) / 2, y), text, font=fnt, fill=color)
    dept = "Department of Computer Science & Engineering"
    fnt = font("arialbi.ttf", 38)
    w = d.textlength(dept, font=fnt)
    x = cx0 + (cx1 - cx0 - w) / 2
    d.text((x, 320), dept, font=fnt, fill="black")
    d.line([(x, 372), (x + w, 372)], fill="black", width=4)
    d.line([(10, 415), (1790, 415)], fill="black", width=4)
    img.save(path)
    return path


def add_cover(doc, practice_label, questions):
    # FRONT PAGE: same template in both docs, on a WHITE page
    banner = make_banner()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(banner, width=Inches(6.8))
    doc.add_paragraph("")
    doc.add_paragraph("")

    details = [
        ("NAME OF THE STUDENT: ", "NADIR HUSSAIN"),
        ("ROLL NO: ", "25MVCSER0415"),
        ("YEAR &SEMESTER: ", "II-II"),
        ("SECTION: ", "F"),
        ("SUBJECT NAME : ", "PYTHON FOR PROBLEM SOLVING LAB"),
    ]
    for label, value in details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.6)
        p.paragraph_format.space_after = Pt(20)
        run = p.add_run(label)
        run.font.size = Pt(12)
        run2 = p.add_run(value)
        run2.font.size = Pt(12)

    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.6)
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run("GITHUB LINK: ")
    run.font.size = Pt(12)
    add_hyperlink(p, REPO_URL, REPO_URL)

    doc.add_page_break()
    title = doc.add_heading(practice_label, level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = doc.add_paragraph("Python for Problem Solving - code and output screenshots")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("Contents", level=1)
    for q in questions:
        doc.add_paragraph("Q%d. %s" % (q[0], q[1]), style="List Number")


def build(path, practice_label, questions):
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    add_cover(doc, practice_label, questions)

    for (qno, heading, aim, fname, sample_in, sample_out) in questions:
        doc.add_page_break()
        doc.add_heading("Experiment %d: %s" % (qno, heading), level=1)
        p = doc.add_paragraph()
        p.add_run("EXPERIMENT NO: ").bold = True
        p.add_run(str(qno))
        doc.add_paragraph("Aim: " + aim)
        doc.add_paragraph("Program file: " + fname)
        doc.add_paragraph("Sample input: " + sample_in)

        p = doc.add_paragraph()
        r = p.add_run("CODE:")
        r.bold = True
        r.font.size = Pt(12)
        doc.add_picture(os.path.join(SHOTS, "q%d_code.png" % qno), width=Inches(6.4))

        p = doc.add_paragraph()
        r = p.add_run("OUTPUT (SCREENSHOT):")
        r.bold = True
        r.font.size = Pt(12)
        doc.add_picture(os.path.join(SHOTS, "q%d_output.png" % qno), width=Inches(6.4))
        doc.add_paragraph("Result: " + sample_out)

    doc.save(path)
    print("saved", path)


def main():
    os.makedirs(DOCS, exist_ok=True)
    practice1 = [q for q in QUESTIONS if q[0] <= 5]
    practice2 = [q for q in QUESTIONS if q[0] >= 6]
    build(os.path.join(DOCS, "Practice_1_Python_for_Problem_Solving.docx"),
          "Practice 1 - Python for Problem Solving (Q1-Q5)", practice1)
    build(os.path.join(DOCS, "Practice_2_Python_for_Problem_Solving.docx"),
          "Practice 2 - Python for Problem Solving (Q6-Q9)", practice2)


if __name__ == "__main__":
    main()
