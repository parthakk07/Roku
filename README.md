# roku 

A lightweight command-line tool built with Python to analyze text files quickly and efficiently.

## Features

*  Count characters (`-c`)
*  Count words (`-w`)
*  Count distinct alphabets (`-d`)
*  Combined character & word count (`-cw` or `-wc`)
*  Combined character, word & distinct alphabet count (`-cwd`)
*  Find words containing a specific text (`-f=text`)
*  Supports multiple files
---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/roku.git
cd roku
```

Install PyInstaller (optional, for building an executable):

```bash
pip install pyinstaller
```

Build the executable:

```bash
python -m PyInstaller -F -n roku tool.py
```

---

## Usage

### Count Characters

```bash
./roku -c file1.txt
```

### Count Words

```bash
./roku -w file1.txt
```

### Count Distinct Alphabets

```bash
./roku -d file1.txt
```

### Count Characters & Words

```bash
./roku -cw file1.txt
```

### Count Characters, Words & Distinct Alphabets

```bash
./roku -cwd file1.txt
```

### Find Words Containing a String

```bash
./roku -f=p file1.txt
```

### Multiple Files

```bash
./roku -cwd -f=s file1.txt file2.txt file3.txt
```

---

## Example Output

```text
File Name           Result
file1.txt           2448 Characters, 423 Words, 40 Distinct Alphabet, 163 Words have 's'
file2.txt           57647 Characters, 10000 Words, 41 Distinct Alphabet, 3895 Words have 's'
file3.txt           28 Characters, 10 Words, 10 Distinct Alphabet, 0 Words have 's'
```

---

## Project Structure

```text
roku/
├── tool.py
├── README.md
├── file1.txt
├── file2.txt
└── file3.txt
```

---

## Tech Stack

* Python 3
* PyInstaller


