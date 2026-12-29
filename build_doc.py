"""Build docs/Python_for_Problem_Solving.docx from screenshots."""
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
OUT = os.path.join(BASE, "docs", "Python_for_Problem_Solving.docx")

REPO_URL = "https://github.com/nadirrrr070324/python-for-problem-solving"

QUESTIONS = [
    ("Basic arithmetic operations using a calculator",
     "Perform addition, subtraction, multiplication and division on two numbers.",
     "q1_basic_calculator.py", "20, 10",
     "Addition: 30.0, Subtraction: 10.0, Multiplication: 200.0, Division: 2.0"),
    ("Grade classification based on marks",
     "Classify a student's grade from marks out of 100 using conditional statements.",
     "q2_grade_classification.py", "85",
     "Grade: A"),
    ("Even or odd",
     "Check whether a given number is even or odd.",
     "q3_even_or_odd.py", "17",
     "17 is Odd"),
    ("Multiplication table",
     "Print the multiplication table of a given number (1 to 10).",
     "q4_multiplication_table.py", "7",
     "7 x 1 = 7 ... 7 x 10 = 70"),
    ("Sum of n natural numbers",
     "Find the sum of the first n natural numbers using a loop.",
     "q5_sum_of_n_natural_numbers.py", "10",
     "Sum of first 10 natural numbers = 55"),
    ("Celsius to Fahrenheit (function)",
     "Convert temperature from Celsius to Fahrenheit using a function.",
     "q6_celsius_to_fahrenheit.py", "37",
     "37.0 Celsius = 98.6 Fahrenheit"),
    ("Largest among three numbers (function)",
     "Find the largest of three numbers using a function.",
     "q7_largest_among_three.py", "10, 25, 7",
     "Largest number is: 25.0"),
    ("Simple interest (function)",
     "Calculate simple interest using a function: SI = P x R x T / 100.",
     "q8_simple_interest.py", "10000, 5, 2",
     "Simple Interest = 1000.0"),
    ("Menu-driven calculator (functions + conditionals)",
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


def centered(doc, text, size=14, bold=False, underline=False, color=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.underline = underline
    if color:
        run.font.color.rgb = RGBColor(*color)
    return p


def add_cover(doc):
    # Institution header (recreated as text; logos in the original template)
    centered(doc, "MALLA REDDY TECHNICAL CAMPUS", size=18, bold=True, color=(0x70, 0x30, 0x9A))
    centered(doc, "A Constituent Unit of MALLA REDDY VISHWAVIDYAPEETH", size=12, bold=True)
    centered(doc, "(Deemed to be University)", size=12, bold=True)
    centered(doc, "Approved by UGC & AICTE New Delhi", size=11)
    centered(doc, "Maisammaguda, Medchal (Dist), Hyderabad - 500100, Telangana", size=11)
    centered(doc, "Department of Computer Science & Engineering", size=14, bold=True, underline=True)
    doc.add_paragraph("")

    details = [
        ("NAME OF THE STUDENT", "NADIR HUSSAIN"),
        ("ROLL NO", "25MVCSER0415"),
        ("YEAR & SEMESTER", "II-II"),
        ("SECTION", "F"),
        ("SUBJECT NAME", "PYTHON FOR PROBLEM SOLVING LAB"),
    ]
    for label, value in details:
        p = doc.add_paragraph()
        run = p.add_run(label + ": ")
        run.bold = True
        run.font.size = Pt(12)
        run2 = p.add_run(value)
        run2.font.size = Pt(12)

    p = doc.add_paragraph()
    run = p.add_run("GITHUB LINK: ")
    run.bold = True
    run.font.size = Pt(12)
    add_hyperlink(p, REPO_URL, REPO_URL)

    doc.add_paragraph("")
    title = doc.add_heading("Python for Problem Solving", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = doc.add_paragraph("9 basic Python programs - code and output screenshots")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("Contents", level=1)
    for heading, *_rest in QUESTIONS:
        doc.add_paragraph(heading, style="List Number")


def main():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    add_cover(doc)

    for i, (heading, aim, fname, sample_in, sample_out) in enumerate(QUESTIONS, start=1):
        doc.add_page_break()
        doc.add_heading("Experiment %d: %s" % (i, heading), level=1)
        p = doc.add_paragraph()
        p.add_run("EXPERIMENT NO: ").bold = True
        p.add_run(str(i))
        doc.add_paragraph("Aim: " + aim)
        doc.add_paragraph("Program file: " + fname)
        doc.add_paragraph("Sample input: " + sample_in)

        p = doc.add_paragraph()
        r = p.add_run("CODE:")
        r.bold = True
        r.font.size = Pt(12)
        doc.add_picture(os.path.join(SHOTS, "q%d_code.png" % i), width=Inches(6.4))

        p = doc.add_paragraph()
        r = p.add_run("OUTPUT (SCREENSHOT):")
        r.bold = True
        r.font.size = Pt(12)
        doc.add_picture(os.path.join(SHOTS, "q%d_output.png" % i), width=Inches(6.4))
        doc.add_paragraph("Result: " + sample_out)

    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
