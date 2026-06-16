# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Launch the Application

**Option A: GUI (Recommended for beginners)**
```bash
python main.py
```

**Option B: CLI (Command-line interface)**
```bash
python main.py --cli
```

### Step 3: Use the Tool

#### To Merge PDFs (GUI):
1. Click "Merge PDFs" tab
2. Click "+ Add PDF" multiple times
3. Choose output filename
4. Click "Merge PDFs"

#### To Merge PDFs (CLI):
1. Select option 1
2. Enter PDF paths (one per line)
3. Type "done" when finished
4. Enter output filename
5. View merged result in output folder

#### To Split PDF (GUI):
1. Click "Split PDF" tab
2. Click "Browse" and select PDF
3. Choose split mode (all pages or specific)
4. Set output directory
5. Click "Split PDF"

#### To Split PDF (CLI):
1. Select option 2
2. Enter PDF path
3. Choose split mode
4. Set output directory
5. View split files in output folder

---

## 📋 Verify Installation

```bash
python verify_installation.py
```

This checks that everything is installed correctly.

---

## 📚 More Information

- **Full Documentation**: See [README.md](README.md)
- **Code Examples**: See [examples.py](examples.py)
- **Configuration**: See [pdf_utility/config.py](pdf_utility/config.py)

---

## 💡 Tips

- **Keep PDFs in a folder**: Organize your PDFs before processing
- **Check output folder**: Results are saved in the `output/` directory
- **Use CLI for automation**: Script CLI commands for batch processing
- **Use GUI for one-off tasks**: Quick and user-friendly interface

---

## ❓ Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'PyPDF2'`
```bash
pip install PyPDF2
```

**Issue**: GUI won't open
```bash
pip install tk
```

**Issue**: Permission denied on output files
- Check folder permissions in File Explorer
- Try saving to Documents folder instead

---

**Happy PDF processing! 🎉**
