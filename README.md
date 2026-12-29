# Python for Problem Solving

Nine basic Python programs, each executed and verified, with screenshots
of the code and the output in two documents (same MRTC cover template,
white front page, in both):

- **Practice 1 (Q1–Q5):** `docs/Practice_1_Python_for_Problem_Solving.docx`
- **Practice 2 (Q6–Q9):** `docs/Practice_2_Python_for_Problem_Solving.docx`

Student: NADIR HUSSAIN · Roll No: 25MVCSER0415 · Section: F

## Questions

| # | Question | File | Practice | Sample Input | Output |
|---|----------|------|----------|--------------|--------|
| 1 | Basic arithmetic operations using a calculator | `q1_basic_calculator.py` | 1 | 20, 10 | Addition 30.0, Subtraction 10.0, Multiplication 200.0, Division 2.0 |
| 2 | Classify a student's grade based on marks | `q2_grade_classification.py` | 1 | 85 | Grade: A |
| 3 | Check whether a given number is even or odd | `q3_even_or_odd.py` | 1 | 17 | 17 is Odd |
| 4 | Multiplication table of a given number | `q4_multiplication_table.py` | 1 | 7 | 7 x 1 = 7 ... 7 x 10 = 70 |
| 5 | Sum of n natural numbers | `q5_sum_of_n_natural_numbers.py` | 1 | 10 | Sum = 55 |
| 6 | Celsius to Fahrenheit using a function | `q6_celsius_to_fahrenheit.py` | 2 | 37 | 37.0 Celsius = 98.6 Fahrenheit |
| 7 | Largest among three numbers using a function | `q7_largest_among_three.py` | 2 | 10, 25, 7 | Largest number is: 25.0 |
| 8 | Simple interest using a function | `q8_simple_interest.py` | 2 | 10000, 5, 2 | Simple Interest = 1000.0 |
| 9 | Menu-driven calculator using functions and conditionals | `q9_menu_driven_calculator.py` | 2 | 1 (add), 15, 25, 5 (exit) | Result: 40.0 |

## Run

```bash
py q1_basic_calculator.py
py q2_grade_classification.py
# ... and so on for q3-q9
```

Each program reads its sample values from the user at the prompts shown
in the output screenshots under `screenshots/`.

## Documents

Both documents contain the same MRTC cover template (white front page
with student details and clickable GitHub link). Practice 1 contains
Q1–Q5 and Practice 2 contains Q6–Q9, each experiment with a screenshot
of the code followed by a screenshot of the output.
Regenerate them (after updating screenshots) with:

```bash
py build_doc.py
```
