"""Tkinter interface for the Student Management System.

Run with:  python main.py   (keep student.py in the same folder)
"""

import tkinter as tk
from tkinter import messagebox, ttk

from student import PASSING_AVERAGE, SUBJECTS, Student

DEPARTMENTS = ("Computer Science", "Information Technology",
               "Engineering", "Business", "Education")
YEARS = ("1st Year", "2nd Year", "3rd Year", "4th Year")
BLUE = "#1010c0"
RED = "#d01010"
GREEN = "#087a08"
CYAN = "#00f0f0"


class StudentApp:
    """The application window. Students are kept in a dict keyed by ID."""

    def __init__(self, root):
        self.root = root
        self.students = {}

        root.title("Student Management System")
        root.geometry("1150x600")
        root.minsize(1000, 550)

        tk.Label(root, text="STUDENT MANAGEMENT SYSTEM", fg=BLUE,
                 bg="white", font=("Arial", 26, "bold"), pady=12,
                 relief="ridge", bd=4).pack(fill="x")

        body = tk.Frame(root, padx=10, pady=10)
        body.pack(fill="both", expand=True)
        self._build_form(body)
        self._build_records(body)

    # ---------- Layout ----------

    def _build_form(self, parent):
        """Create the input fields and action buttons on the left."""
        panel = tk.LabelFrame(parent, text="Student Information", fg=RED,
                              font=("Arial", 13, "bold"), padx=10, pady=10)
        panel.pack(side="left", fill="y", padx=(0, 10))

        self.id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.dept_var = tk.StringVar()
        self.year_var = tk.StringVar()
        self.score_vars = {subject: tk.StringVar() for subject in SUBJECTS}

        info = self._section(panel, "Personal and course details")
        self._add_row(info, 0, "Student ID", ttk.Entry(
            info, textvariable=self.id_var, width=28))
        self._add_row(info, 1, "Name", ttk.Entry(
            info, textvariable=self.name_var, width=28))
        self._add_row(info, 2, "Department", ttk.Combobox(
            info, textvariable=self.dept_var, values=DEPARTMENTS,
            state="readonly", width=26))
        self._add_row(info, 3, "Year", ttk.Combobox(
            info, textvariable=self.year_var, values=YEARS,
            state="readonly", width=26))

        grades = self._section(panel, "Grades (0 to 100)")
        for row, subject in enumerate(SUBJECTS):
            self._add_row(grades, row, subject, ttk.Entry(
                grades, textvariable=self.score_vars[subject], width=28))

        buttons = tk.Frame(panel)
        buttons.pack(fill="x", pady=(8, 0))
        actions = (("Save", self.add_student),
                   ("Update", self.update_student),
                   ("Delete", self.delete_student),
                   ("Reset", self.reset_form))
        for text, command in actions:
            self._button(buttons, text, command).pack(
                side="left", expand=True, fill="x", padx=2)

    def _build_records(self, parent):
        """Create the search bar and student table on the right."""
        panel = tk.LabelFrame(parent, text="Student Records", fg=RED,
                              font=("Arial", 13, "bold"), padx=10, pady=10)
        panel.pack(side="left", fill="both", expand=True)

        search = tk.Frame(panel)
        search.pack(fill="x", pady=(0, 8))
        tk.Label(search, text="Search by Student ID", bg=GREEN, fg="white",
                 font=("Arial", 10, "bold"), padx=6, pady=4).pack(side="left")
        self.search_var = tk.StringVar()
        entry = ttk.Entry(search, textvariable=self.search_var, width=20)
        entry.pack(side="left", padx=8)
        entry.bind("<Return>", lambda event: self.search_student())
        self._button(search, "Search", self.search_student).pack(
            side="left", padx=2)
        self._button(search, "Show all", self.show_all).pack(
            side="left", padx=2)

        table = tk.Frame(panel)
        table.pack(fill="both", expand=True)
        columns = ("ID", "Name", "Department", "Year",
                   *SUBJECTS, "Average", "Status")
        self.tree = ttk.Treeview(table, columns=columns, show="headings",
                                 selectmode="browse")
        for column in columns:
            self.tree.heading(column, text=column)
            width = 140 if column in ("Name", "Department") else 80
            self.tree.column(column, width=width, minwidth=60,
                             stretch=False, anchor="center")
        self.tree.tag_configure("Pass", foreground=GREEN)
        self.tree.tag_configure("Fail", foreground=RED)

        y_scroll = ttk.Scrollbar(table, orient="vertical",
                                 command=self.tree.yview)
        x_scroll = ttk.Scrollbar(table, orient="horizontal",
                                 command=self.tree.xview)
        self.tree.configure(yscrollcommand=y_scroll.set,
                            xscrollcommand=x_scroll.set)
        y_scroll.pack(side="right", fill="y")
        x_scroll.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.load_selected)

        tk.Label(panel, text=f"Passing average: {PASSING_AVERAGE}").pack(
            anchor="w")

    @staticmethod
    def _section(parent, title):
        frame = tk.LabelFrame(parent, text=title, fg=GREEN,
                              font=("Arial", 10, "bold"), padx=8, pady=6)
        frame.pack(fill="x", pady=(0, 8))
        return frame

    @staticmethod
    def _add_row(parent, row, text, widget):
        tk.Label(parent, text=text, width=12, anchor="w").grid(
            row=row, column=0, sticky="w", pady=3)
        widget.grid(row=row, column=1, sticky="w", pady=3)

    @staticmethod
    def _button(parent, text, command):
        return tk.Button(parent, text=text, command=command, bg=CYAN,
                         fg="black", font=("Arial", 10, "bold"), padx=10)

    # ---------- Event callbacks ----------

    def _read_form(self):
        """Return a Student built from the form, or None if input is bad."""
        scores = {s: var.get() for s, var in self.score_vars.items()}
        try:
            return Student(self.id_var.get(), self.name_var.get(),
                           self.dept_var.get(), self.year_var.get(), scores)
        except ValueError as error:
            messagebox.showerror("Invalid input", str(error))
            return None

    def add_student(self):
        student = self._read_form()
        if student is None:
            return
        if student.student_id in self.students:
            messagebox.showerror("Duplicate ID",
                                 "That Student ID already exists.")
            return
        self.students[student.student_id] = student
        self.show_all()
        self.reset_form()
        messagebox.showinfo("Saved", f"{student.name} was saved.")

    def update_student(self):
        student = self._read_form()
        if student is None:
            return
        if student.student_id not in self.students:
            messagebox.showerror("Not found",
                                 "No saved student has that ID.")
            return
        self.students[student.student_id] = student
        self.show_all()
        messagebox.showinfo("Updated", f"{student.name} was updated.")

    def delete_student(self):
        student_id = self.id_var.get().strip()
        if student_id not in self.students:
            messagebox.showerror("Not found",
                                 "Select a student or enter a saved ID.")
            return
        name = self.students[student_id].name
        if messagebox.askyesno("Confirm delete", f"Delete {name}?"):
            del self.students[student_id]
            self.show_all()
            self.reset_form()

    def reset_form(self):
        for var in (self.id_var, self.name_var, self.dept_var,
                    self.year_var, *self.score_vars.values()):
            var.set("")
        self.tree.selection_remove(*self.tree.selection())

    def search_student(self):
        student_id = self.search_var.get().strip()
        if not student_id:
            messagebox.showwarning("Search", "Enter a Student ID.")
        elif student_id not in self.students:
            messagebox.showinfo("Search", "No student has that ID.")
        else:
            self._fill_table([self.students[student_id]])

    def show_all(self):
        self.search_var.set("")
        self._fill_table(self.students.values())

    def _fill_table(self, students):
        """Replace the table contents with the given students."""
        self.tree.delete(*self.tree.get_children())
        for student in students:
            status = student.get_status()
            values = (student.student_id, student.name, student.department,
                      student.year,
                      *(f"{score:g}" for score in student.scores.values()),
                      f"{student.calculate_average():.2f}", status)
            self.tree.insert("", "end", iid=student.student_id,
                             values=values, tags=(status,))

    def load_selected(self, event):
        """Copy the clicked row into the form for editing or deleting."""
        selection = self.tree.selection()
        if not selection:
            return
        student = self.students[selection[0]]
        self.id_var.set(student.student_id)
        self.name_var.set(student.name)
        self.dept_var.set(student.department)
        self.year_var.set(student.year)
        for subject, var in self.score_vars.items():
            var.set(f"{student.scores[subject]:g}")


def main():
    root = tk.Tk()
    StudentApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
