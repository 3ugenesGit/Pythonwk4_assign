
# 📄 File Read & Write Program

## 📌 Overview

This Python program reads a file provided by the user, modifies its contents (by converting text to **uppercase**), and writes the modified version to a new file.

It also includes **error handling** to manage common issues like missing files or permission errors.

---

## ⚙️ How It Works

1. The program asks the user for the name of a file to read.
2. It attempts to open and read the file.
3. The text content is modified (converted to uppercase).
4. The modified content is written into a new file named:

   ```
   modified_<original_filename>
   ```

   Example: If the input file is `notes.txt`, the output file will be `modified_notes.txt`.
5. The program prints a success message if everything works, or an error message otherwise.

---

## ▶️ Example Run

### Input

File: `notes.txt`

```
Python is fun.
File handling is important.
Practice makes perfect.
```

### Program Run

```
Enter the filename to read: notes.txt
✅ File read successfully! Modified content written to 'modified_notes.txt'.
```

### Output File (`modified_notes.txt`)

```
PYTHON IS FUN.
FILE HANDLING IS IMPORTANT.
PRACTICE MAKES PERFECT.
```

---

## 🛡️ Error Handling

* **FileNotFoundError** → If the file doesn’t exist.
* **PermissionError** → If the file cannot be accessed due to restrictions.
* **Other Exceptions** → Any other unexpected error is also caught and displayed.

---

## 🚀 How to Run

1. Save the Python script as `file_read_write.py`.
2. Create or have a text file (e.g., `notes.txt`) in the same directory.
3. Run the program:

   ```bash
   python file_read_write.py
   ```
4. Enter the filename when prompted.

---

