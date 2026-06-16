# 📄 PDF Merger & Splitter

A professional-grade Python utility for merging and splitting PDF files with both **Command-Line Interface (CLI)** and **Graphical User Interface (GUI)**.

## ✨ Features

- **Merge PDFs**: Combine multiple PDF files into a single document
- **Split PDFs**: Extract individual pages or custom page ranges from PDFs
- **PDF Info**: View metadata about PDF files (pages, size, author, title)
- **Dual Interface**: Choose between CLI for scripts/automation or GUI for user-friendly operation
- **Error Handling**: Robust validation and error messages
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 🔧 Technical Stack

- **Language**: Python 3.7+
- **PDF Processing**: PyPDF2 3.0.1
- **GUI Framework**: Tkinter (built-in with Python)
- **File Handling**: Python standard library

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## 🚀 Installation

### 1. Clone or Download the Project

```bash
cd "PDF Merger & Splitter"
```

### 2. Install Dependencies

```bash
# On Windows
pip install -r requirements.txt

# On macOS/Linux
pip3 install -r requirements.txt
```

### 3. Verify Installation

```bash
# Check if PyPDF2 is installed
python -c "import PyPDF2; print(f'PyPDF2 version: {PyPDF2.__version__}')"
```

## 💻 Usage

### Launch GUI (Default)

```bash
# Most user-friendly approach
python main.py

# Or explicitly specify GUI
python main.py --gui
```

### Launch CLI

```bash
# For terminal-based operation
python main.py --cli
```

### Show Help

```bash
python main.py --help
```

---

## 📚 GUI Interface Guide

### Merge Tab
1. Click **+ Add PDF** to select PDF files
2. Files appear in the list
3. Modify the output filename in "Output File" field
4. Click **Merge PDFs** button
5. Merged file is created at specified location

### Split Tab
1. Click **Browse** to select the PDF to split
2. Choose split mode:
   - **Split all pages individually**: Creates separate PDF for each page
   - **Extract specific pages**: Enter comma-separated page numbers (e.g., 1,3,5)
3. Specify output directory
4. Click **Split PDF** button
5. Split files are created in the output directory

### Info Tab
1. Click **Browse** to select a PDF
2. Click **Get Info** to view metadata
3. Information displays:
   - Filename
   - Number of pages
   - File size
   - Author
   - Title

---

## 🖥️ CLI Interface Guide

### Main Menu
The CLI provides an interactive menu:
```
============================================================
               PDF Merger & Splitter
============================================================

  1. Merge PDF Files
  2. Split PDF File
  3. Get PDF Information
  4. Exit
```

### Merge Operation (CLI)
1. Select option **1** from menu
2. Provide PDF file paths (one per line)
3. Type `done` when finished adding files
4. Specify output file path
5. Operation executes and displays progress

### Split Operation (CLI)
1. Select option **2** from menu
2. Provide the input PDF file path
3. Choose split mode:
   - Extract all pages individually
   - Extract specific page numbers
4. Specify output directory
5. Operation executes and displays results

### Info Operation (CLI)
1. Select option **3** from menu
2. Provide PDF file path
3. Metadata displays with file information

---

## 📁 Project Structure

```
PDF Merger & Splitter/
├── main.py                 # Entry point for both CLI and GUI
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── pdf_utility/
│   ├── __init__.py        # Package initialization
│   ├── core.py            # Core PDF operations (merge, split)
│   ├── cli.py             # Command-line interface
│   └── gui.py             # Graphical user interface
├── sample_pdfs/           # Directory for sample PDF files
└── output/                # Directory for output files
```

---

## 🎯 Code Structure & Comments

### Core Module (core.py)
The `PDFProcessor` class handles all PDF operations:

```python
processor = PDFProcessor()

# Merge PDFs
success, message = processor.merge_pdfs(
    ['file1.pdf', 'file2.pdf'],
    'output.pdf'
)

# Split PDF
success, message = processor.split_pdf(
    'input.pdf',
    'output_directory',
    pages=[1, 2, 5]  # Optional: specific pages
)

# Get PDF info
info = processor.get_pdf_info('document.pdf')
```

### CLI Module (cli.py)
The `CLIInterface` class provides terminal interaction:
- `merge_operation()`: Guide user through merge process
- `split_operation()`: Guide user through split process
- `info_operation()`: Display PDF information
- `run()`: Main CLI loop

### GUI Module (gui.py)
The `PDFUtilityGUI` class provides graphical interface with tabs:
- **Merge Tab**: File list, add/remove buttons, merge functionality
- **Split Tab**: File selector, mode selection, split functionality
- **Info Tab**: File browser, information display

---

## 🔄 Workflow Examples

### Example 1: Merge Multiple Reports

**CLI Approach**:
```
1. Select "Merge PDF Files"
2. Add: report_jan.pdf, report_feb.pdf, report_mar.pdf
3. Output: quarterly_report.pdf
4. Files are merged in the order provided
```

**GUI Approach**:
1. Click "Merge PDFs" tab
2. Click "+ Add PDF" three times to select reports
3. Change output to "quarterly_report.pdf"
4. Click "Merge PDFs"

### Example 2: Extract First 5 Pages from Document

**CLI Approach**:
```
1. Select "Split PDF File"
2. Specify document.pdf
3. Choose "Extract specific pages"
4. Enter: 1,2,3,4,5
5. Pages extracted to output directory
```

**GUI Approach**:
1. Click "Split PDF" tab
2. Browse and select document.pdf
3. Select "Extract specific pages"
4. Enter "1,2,3,4,5" in pages field
5. Click "Split PDF"

---

## 🛡️ Error Handling

The application includes comprehensive error handling:

- **File Not Found**: Validates existence before processing
- **Invalid Format**: Checks for .pdf extension
- **Empty PDFs**: Detects and rejects empty files
- **Corrupted Files**: Attempts to validate file integrity
- **Page Range**: Validates page numbers match PDF content
- **Permissions**: Handles file access errors gracefully

---

## 📊 Features in Detail

### Merge Operation
- Maintains PDF order as specified
- Validates all files before merging
- Creates output directory if needed
- Preserves PDF content and formatting
- Supports unlimited file count

### Split Operation
- Extracts individual pages accurately
- Supports custom page ranges
- Generates clear output filenames
- Preserves image and text quality
- Progress feedback during extraction

### Information Display
- File size in megabytes
- Total page count
- Author metadata
- Document title
- File path and name

---

## 🔍 Troubleshooting

### Issue: ModuleNotFoundError: No module named 'PyPDF2'
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: tkinter not available (GUI won't start)
**Solution**: Install tkinter for your system
```bash
# Windows (usually pre-installed)
# No action needed

# macOS
brew install python-tk

# Linux (Ubuntu/Debian)
sudo apt-get install python3-tk
```

### Issue: Permission denied when writing output
**Solution**: Ensure write permissions to output directory
```bash
# macOS/Linux: Fix permissions
chmod -R 755 output/
```

### Issue: PDF file appears corrupted after merge
**Solution**: Verify source PDFs are not corrupted before merging
```python
# Use Info tab/operation to check individual PDFs first
```

---

## 🎓 Learning Points

This project demonstrates:

1. **PyPDF2 Library**: Professional PDF manipulation
2. **File I/O Operations**: Reading and writing files safely
3. **GUI Development**: Tkinter interface design patterns
4. **CLI Development**: User-friendly terminal interfaces
5. **Error Handling**: Comprehensive validation and exception handling
6. **Code Organization**: Modular, maintainable architecture
7. **Threading**: Non-blocking GUI operations
8. **Documentation**: Well-commented, professional code

---

## 📝 Code Quality

- **Type Hints**: Clear parameter and return types
- **Docstrings**: Comprehensive documentation for all functions
- **Comments**: Inline comments explaining complex logic
- **Error Handling**: Try-except blocks with meaningful messages
- **Validation**: Input validation at all stages
- **Modularity**: Separated concerns (core, CLI, GUI)

---

## 🚀 Future Enhancements

Potential features for future versions:

- PDF compression
- Watermark addition
- PDF encryption/decryption
- Batch processing
- Scheduled operations
- Cloud storage integration
- Web interface

---

## 📄 License

This project is provided as-is for educational and personal use.

---

## 👥 Support

For issues or suggestions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Review code comments for detailed explanations
4. Test with sample PDFs first

---

## 🎉 Quick Start Checklist

- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Run `python main.py` to launch GUI
- [ ] Or run `python main.py --cli` for CLI
- [ ] Test with sample PDFs
- [ ] Enjoy!

---

**Version**: 1.0.0  
**Last Updated**: May 2026  
**Status**: ✅ Production Ready
