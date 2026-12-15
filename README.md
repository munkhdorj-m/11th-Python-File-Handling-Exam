# File Handling Exam (AS Level)

**Rules**

- Write each function in its own box. Do not change the function names or parameters.
- Functions **return** their answer where the exercise says so — do not print.
- Always **close** every file you open.
- The files are in the same folder as your program. Use the file name exactly as it is
  passed to the function.
- Each exercise is marked on its own.
- Total: **20 marks**.

---

## Exercise 1 – Count above

**[6 marks]**

Write the function `CountAbove(FileName, Limit)`.

- The file `FileName` stores one whole number on each line.
- Return how many numbers in the file are **greater than** `Limit`.
- A number **equal** to `Limit` is **not** counted.

**Example:**

`numbers.txt` contains:

    12
    7
    30
    45
    9

    Input:
      print(CountAbove("numbers.txt", 10))
      print(CountAbove("numbers.txt", 40))

    Output:
      3
      1

---

## Exercise 2 – Times table

**[6 marks]**

Write the procedure `SaveTable(FileName, Number)`.

- Write the times table for `Number`, from 1 to 10, to the file `FileName`.
- Each line has the format: `<Number> x <1..10> = <answer>`
- There is exactly **one space** on each side of `x` and `=`.
- If the file already exists, its old contents are **replaced**.
- The procedure does not return anything.

**Example:**

    Input:
      SaveTable("table.txt", 7)

`table.txt` now contains:

    7 x 1 = 7
    7 x 2 = 14
    7 x 3 = 21
    7 x 4 = 28
    7 x 5 = 35
    7 x 6 = 42
    7 x 7 = 49
    7 x 8 = 56
    7 x 9 = 63
    7 x 10 = 70

---

## Exercise 3 – Passed students

**[8 marks]**

Write the function `SavePassed(InFile, OutFile)`.

- Each line of `InFile` stores a student's name and score, separated by a comma:
  `Name,Score`
- A student **passes** if their score is **50 or more**.
- Write the **name** of each student who passed to `OutFile`, one name per line,
  in the same order as `InFile`.
- If `OutFile` already exists, its old contents are **replaced**.
- Return the **number** of students who passed.

**Example:**

`results.txt` contains:

    Anu,85
    Bat,42
    Tom,67
    Saraa,30
    Nomin,50

    Input:
      print(SavePassed("results.txt", "passed.txt"))

    Output:
      3

`passed.txt` now contains:

    Anu
    Tom
    Nomin
