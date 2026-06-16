# Contributing to PDF Merger & Splitter

Thank you for your interest in contributing! This document provides guidelines for developers.

## Code Structure Overview

### Core Modules

**`pdf_utility/core.py`** - PDF Operations
- `PDFProcessor` class: Main API for PDF operations
- Methods: `merge_pdfs()`, `split_pdf()`, `get_pdf_info()`
- Error handling and validation

**`pdf_utility/cli.py`** - Command-Line Interface
- `CLIInterface` class: Terminal-based user interface
- Interactive menu system
- Input validation and feedback

**`pdf_utility/gui.py`** - Graphical Interface
- `PDFUtilityGUI` class: Tkinter-based GUI
- Tabbed interface (Merge, Split, Info)
- Threading for non-blocking operations

**`pdf_utility/config.py`** - Configuration
- Application constants
- Path management
- Utility functions

## Code Style Guidelines

### Comments
- Use docstrings for all functions and classes
- Explain the "why", not just the "what"
- Use comments for complex logic
- Include type hints in function signatures

### Naming Conventions
```python
# Variables: snake_case
pdf_files = []
output_path = "merged.pdf"

# Classes: PascalCase
class PDFProcessor:
    pass

# Constants: UPPER_SNAKE_CASE
MAX_FILE_SIZE = 500
DEFAULT_OUTPUT_FILENAME = "output.pdf"
```

### Error Handling
- Always validate input before processing
- Catch specific exceptions
- Provide meaningful error messages
- Return status tuples: (success: bool, message: str)

Example:
```python
def process_pdf(file_path: str) -> Tuple[bool, str]:
    """Process a PDF file."""
    if not os.path.exists(file_path):
        return False, f"File not found: {file_path}"
    
    try:
        # Process file
        return True, "Processing completed"
    except Exception as e:
        return False, f"Error: {str(e)}"
```

## Development Workflow

### Setup Development Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Making Changes

1. **Create a branch** for your feature
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** with proper comments

3. **Test your changes**
   ```bash
   python verify_installation.py
   python main.py --cli
   python main.py
   ```

4. **Run examples** to verify functionality
   ```bash
   python examples.py
   ```

### Adding New Features

#### Example: Add a New Operation

1. **Add method to `core.py`**:
   ```python
   def new_operation(self, input_file: str, output_file: str) -> Tuple[bool, str]:
       """
       Description of the operation.
       
       Args:
           input_file (str): Input file path
           output_file (str): Output file path
       
       Returns:
           Tuple[bool, str]: Success status and message
       """
       try:
           # Implementation
           return True, "Operation successful"
       except Exception as e:
           return False, f"Operation failed: {str(e)}"
   ```

2. **Add CLI support in `cli.py`**:
   ```python
   def operation_menu_option(self):
       """Handle the new operation."""
       # Get user input
       # Call processor.new_operation()
       # Display results
   ```

3. **Add GUI support in `gui.py`**:
   ```python
   def setup_operation_tab(self):
       """Set up tab for new operation."""
       # Create UI elements
       # Wire up event handlers
   ```

4. **Update documentation** in README.md

5. **Add example** in examples.py

## Testing

### Manual Testing Checklist

- [ ] Create test PDFs in `sample_pdfs/`
- [ ] Test merge with 2+ files
- [ ] Test split (all pages)
- [ ] Test split (specific pages)
- [ ] Test with invalid files
- [ ] Test with empty PDFs
- [ ] Test file permissions
- [ ] Test long file paths
- [ ] Test special characters in filenames

### Error Cases to Test

```python
# Non-existent file
# Empty PDF
# Corrupted PDF
# Invalid page numbers
# Permission denied
# Disk full (if possible)
# Invalid output path
```

## Performance Considerations

- **Large PDFs**: Test with 100+ page documents
- **Memory usage**: Monitor for memory leaks
- **Threading**: Ensure GUI remains responsive
- **File I/O**: Optimize read/write operations

## Documentation

### Docstring Format

```python
def function_name(param1: str, param2: int) -> bool:
    """
    One-line summary of what function does.
    
    Longer description explaining the purpose,
    behavior, and any important details.
    
    Args:
        param1 (str): Description of param1
        param2 (int): Description of param2
    
    Returns:
        bool: Description of return value
    
    Raises:
        ValueError: When something is invalid
        FileNotFoundError: When file not found
    
    Example:
        >>> result = function_name("test", 42)
        >>> print(result)
        True
    """
    pass
```

## Commit Messages

Use clear, descriptive commit messages:

```
Add split PDF functionality to CLI interface

- Implement page range extraction
- Add input validation for page numbers
- Update CLI menu with new option
- Add tests for split operation

Closes #123
```

## Release Process

1. Update version in `__init__.py` and `setup.py`
2. Update `README.md` with new features
3. Create release branch
4. Tag release: `git tag v1.0.0`
5. Build package: `python setup.py sdist bdist_wheel`
6. Upload to PyPI: `twine upload dist/*`

## Reporting Issues

When reporting bugs, include:
- Python version
- Operating system
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages/traceback

## Questions?

- Check existing issues and documentation
- Review code comments
- Run verify_installation.py
- Test with examples.py

---

Thank you for contributing! 🙏
