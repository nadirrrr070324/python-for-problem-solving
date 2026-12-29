"""Build docs/Python_for_Problem_Solving.docx from screenshots."""
import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
OUT = os.path.join(BASE, "docs", "Python_for_Problem_Solving.docx")

QUESTIONS = [
    ("Q1. Basic arithmetic operations using a calculator",
     "Perform addition, subtraction, multiplication and division on two numbers.",
     "q1_basic_calculator.py", "20, 10",
     "Addition: 30.0, Subtraction: 10.0, Multiplication: 200.0, Division: 2.0"),
    ("Q2. Grade classification based on marks",
     "Classify a student's grade from marks out of 100 using conditional statements.",
     "q2_grade_classification.py", "85",
     "Grade: A"),
    ("Q3. Even or odd",
     "Check whether a given number is even or odd.",
     "q3_even_or_odd.py", "17",
     "17 is Odd"),
    ("Q4. Multiplication table",
     "Print the multiplication table of a given number (1 to 10).",
     "q4_multiplication_table.py", "7",
     "7 x 1 = 7 ... 7 x 10 = 70"),
    ("Q5. Sum of n natural numbers",
     "Find the sum of the first n natural numbers using a loop.",
     "q5_sum_of_n_natural_numbers.py", "10",
     "Sum of first 10 natural numbers = 55"),
    ("Q6. Celsius to Fahrenheit (function)",
     "Convert temperature from Celsius to Fahrenheit using a function.",
     "q6_celsius_to_fahrenheit.py", "37",
     "37.0 Celsius = 98.6 Fahrenheit"),
    ("Q7. Largest among three numbers (function)",
     "Find the largest of three numbers using a function.",
     "q7_largest_among_three.py", "10, 25, 7",
     "Largest number is: 25.0"),
    ("Q8. Simple interest (function)",
     "Calculate simple interest using a function: SI = P x R x T / 100.",
     "q8_simple_interest.py", "10000, 5, 2",
     "Simple Interest = 1000.0"),
    ("Q9. Menu-driven calculator (functions + conditionals)",
     "Menu-driven calculator using functions and conditional statements.",
     "q9_menu_driven_calculator.py", "Choice 1, 15, 25, then 5 (Exit)",
     "Result: 40.0"),
]


def main():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    title = doc.add_heading("Python for Problem Solving", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = doc.add_paragraph("9 basic Python programs - code and output screenshots")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("")

    doc.add_heading("Contents", level=1)
    for i, (heading, *_rest) in enumerate(QUESTIONS, start=1):
        doc.add_paragraph(heading, style="List Number")

    for i, (heading, aim, fname, sample_in, sample_out) in enumerate(QUESTIONS, start=1):
        doc.add_page_break()
        doc.add_heading(heading, level=1)
        doc.add_paragraph("Aim: " + aim)
        doc.add_paragraph("Program file: " + fname)
        doc.add_paragraph("Sample input: " + sample_in)

        doc.add_heading("Code", level=2)
        code_img = os.path.join(SHOTS, "q%d_code.png" % i)
        doc.add_picture(code_img, width=Inches(6.4))

        doc.add_heading("Output", level=2)
        out_img = os.path.join(SHOTS, "q%d_output.png" % i)
        doc.add_picture(out_img, width=Inches(6.4))
        doc.add_paragraph("Result: " + sample_out)

    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
