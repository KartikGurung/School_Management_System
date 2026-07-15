# Student Management System

A simple Python-based student management system for managing student records, including adding, viewing, searching, and analyzing student data.

## Features

- **Add Student**: Add new students with roll number, name, and marks
- **View Students**: Display all student records with their grades
- **Search Student**: Find a student by roll number
- **Update Marks**: Modify a student's marks
- **Delete Student**: Remove a student from the system
- **Show Topper**: Display the student with the highest marks
- **Average Marks**: Calculate and display the average marks of all students
- **Sort Students**: Sort students by marks, name, or roll number
- **Grade Statistics**: View the distribution of grades across all students
- **Total Students**: Display the total number of students in the system

## Grade System

Students are graded on the following scale:

| Grade | Marks Range |
|-------|-------------|
| A+    | 90-100      |
| A     | 80-89       |
| B     | 70-79       |
| C     | 60-69       |
| D     | 40-59       |
| Fail  | 0-39        |

## File Structure

- `main.py` - Main application with menu interface and core functions
- `students.py` - Student class definition with validation and utility methods
- `README.md` - This documentation file

## How to Run

```bash
python main.py
```

The program will display an interactive menu where you can:
1. Select an option by entering the corresponding number
2. Follow the prompts to enter required information
3. View the results or confirmations

## Input Validation

- Roll numbers must be unique
- Marks must be between 0 and 100
- Student names cannot be empty
- Invalid inputs will prompt you to re-enter the correct data

## Usage Example

```
==============================
 Student Management System
==============================
1. Add Student
2. View Students
3. Search Student
4. Update Marks
5. Delete Student
6. Show Topper
7. Average Marks
8. Sort Students
9. Grade Statistics
10. Total Students
11. Exit

Enter your choice: 1
Enter Roll Number: 101
Enter Name: John Doe
Enter Marks: 85
Student Added Successfully.
```

## Class Information

The system is associated with **Programming Pathshala** school.

## Error Handling

The system includes robust error handling for:
- Non-integer inputs for roll numbers and marks
- Invalid mark ranges (outside 0-100)
- Duplicate roll numbers
- Empty student records
