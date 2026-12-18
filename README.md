# File Handling Exam 2 (AS Level)

**Rules**

- Write each function in its own box. Do not change the function names or parameters.
- Functions **return** their answer — do not print.
- Always **close** every file you open.
- The files are in the same folder as your program. Use the file name exactly as it is
  passed to the function.
- Each exercise is marked on its own.
- Total: **10 marks**.

---

## Exercise 1 – Highest score

**[5 marks]**

Write the function `HighestScore(FileName)`.

- Each line of the file stores a student's name and score, separated by a comma:
  `Name,Score`
- Return the **name** of the student with the **highest** score.
- If two students have the same highest score, return the one that comes **first**
  in the file.

**Example:**

`scores.txt` contains:

    Anu,85
    Bat,42
    Tom,91
    Saraa,67

    Input:
      print(HighestScore("scores.txt"))

    Output:
      Tom

---

## Exercise 2 – Add a score

**[5 marks]**

Write the function `AddScore(FileName, Name, Score)`.

- Add a new line `Name,Score` to the **end** of the file. The lines already in the
  file must **not** be deleted.
- If the file does not exist yet, it is created.
- After adding the line, return the **total number of lines** now in the file.

**Example:**

`scores.txt` contains:

    Anu,85
    Bat,42
    Tom,91
    Saraa,67

    Input:
      print(AddScore("scores.txt", "Nomin", 73))

    Output:
      5

`scores.txt` now contains:

    Anu,85
    Bat,42
    Tom,91
    Saraa,67
    Nomin,73
