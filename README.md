# Student Management System

A desktop application for managing student records, built with Python and tkinter.

## Requirements

- Python 3.6 or later
- tkinter (included with the standard Windows and macOS installers from python.org; on Ubuntu or Debian, install it with `sudo apt install python3-tk`)

## How to run

1. Put `main.py` and `student.py` in the same folder.
2. Open a terminal in that folder.
3. Run `python main.py` (use `python3 main.py` on macOS or Linux).

## How to use

- **Save:** fill in every field, then click Save to add a student.
- **Update:** click a student in the table, edit the details, then click Update. The Student ID identifies the record, so keep it unchanged.
- **Delete:** click a student, click Delete, then confirm.
- **Reset:** clear the form.
- **Search:** type a Student ID, then click Search or press Enter.
- **Show all:** return to the full list.

## Passing threshold

A student passes with an average of **75.0 or higher**; otherwise the status is Fail. The average is taken over four grades: Math, Science, English and Programming. To change the threshold, edit `PASSING_AVERAGE` in `student.py`.

## Additional features

- Update and delete records
- Search by Student ID
- Department and year drop-down lists
- Pass rows shown in green and Fail rows in red
- Duplicate Student IDs are rejected
- Confirmation before deleting

## Input validation

An error message appears if a required field is empty, or if a grade is not a number from 0 to 100.

## Project structure

| File | Purpose |
|---|---|
| `student.py` | `Student` class: validation, average and Pass/Fail logic |
| `main.py` | tkinter interface and event callbacks |

## Limitation

Records are stored in memory only and are cleared when the program closes.
