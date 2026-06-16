"""
PDF Utility Configuration and Constants
========================================
This module defines configuration constants and utility functions
used throughout the PDF utility application.

Contains:
- Application settings
- File paths
- Format strings
- Color codes
"""

import os

# Application Information
APP_NAME = "PDF Merger & Splitter"
APP_VERSION = "1.0.0"
APP_AUTHOR = "PDF Utility Team"

# File Paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_PDF_DIR = os.path.join(PROJECT_ROOT, "sample_pdfs")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

# PDF Settings
SUPPORTED_EXTENSIONS = ['.pdf']
MAX_FILE_SIZE_MB = 500  # Maximum PDF file size in MB
DEFAULT_OUTPUT_FILENAME = "output.pdf"

# GUI Settings
GUI_WINDOW_WIDTH = 700
GUI_WINDOW_HEIGHT = 600
GUI_FONT_FAMILY = "Arial"
GUI_FONT_SIZE = 10

# CLI Settings
CLI_MENU_WIDTH = 60
CLI_SEPARATOR = "=" * CLI_MENU_WIDTH

# Status Messages
STATUS_READY = "Ready"
STATUS_PROCESSING = "Processing..."
STATUS_SUCCESS = "Operation completed successfully"
STATUS_ERROR = "An error occurred"

# Error Messages
ERROR_FILE_NOT_FOUND = "File not found: {}"
ERROR_NOT_PDF = "File is not a valid PDF: {}"
ERROR_PDF_EMPTY = "PDF file is empty: {}"
ERROR_INVALID_PAGE_RANGE = "Invalid page range specified"
ERROR_MERGE_FAILED = "PDF merge operation failed: {}"
ERROR_SPLIT_FAILED = "PDF split operation failed: {}"
ERROR_NO_FILES_SELECTED = "No files selected for operation"
ERROR_INVALID_OUTPUT_PATH = "Invalid output path specified"

# Success Messages
SUCCESS_MERGE_COMPLETE = "Successfully merged {} PDF(s)"
SUCCESS_SPLIT_COMPLETE = "Successfully extracted {} page(s)"
SUCCESS_FILE_CREATED = "Output file created: {}"


def ensure_output_directory():
    """
    Ensure the output directory exists, creating it if necessary.
    
    Returns:
        str: Path to the output directory
    
    This function is called during initialization to prepare
    the file system for output files.
    """
    if not os.path.exists(OUTPUT_DIR):
        try:
            os.makedirs(OUTPUT_DIR)
            print(f"Created output directory: {OUTPUT_DIR}")
        except Exception as e:
            print(f"Error creating output directory: {e}")
    
    return OUTPUT_DIR


def get_valid_pdf_files(directory: str):
    """
    Get a list of all valid PDF files in a directory.
    
    Args:
        directory (str): Path to directory to scan
    
    Returns:
        list: List of PDF file paths in the directory
    
    This function is useful for batch operations or finding
    all PDFs in a folder.
    """
    pdf_files = []
    
    try:
        # Check if directory exists
        if not os.path.isdir(directory):
            return pdf_files
        
        # Iterate through files in directory
        for file in os.listdir(directory):
            # Check if file has .pdf extension
            if file.lower().endswith('.pdf'):
                full_path = os.path.join(directory, file)
                # Verify it's a file (not a subdirectory)
                if os.path.isfile(full_path):
                    pdf_files.append(full_path)
    
    except Exception as e:
        print(f"Error scanning directory: {e}")
    
    return sorted(pdf_files)


def format_file_size(size_bytes: int, precision: int = 2) -> str:
    """
    Convert bytes to human-readable file size format.
    
    Args:
        size_bytes (int): File size in bytes
        precision (int): Decimal places for formatting
    
    Returns:
        str: Formatted file size (e.g., "2.5 MB")
    
    Examples:
        >>> format_file_size(1024)
        '1.0 KB'
        >>> format_file_size(1048576)
        '1.0 MB'
        >>> format_file_size(1073741824)
        '1.0 GB'
    """
    # Define size units and their byte values
    units = [
        ('B', 1),
        ('KB', 1024),
        ('MB', 1024 ** 2),
        ('GB', 1024 ** 3),
        ('TB', 1024 ** 4)
    ]
    
    # Start from the largest unit
    size = float(size_bytes)
    unit = 'B'
    
    # Find appropriate unit
    for u, value in reversed(units):
        if size >= value:
            size = size / value
            unit = u
            break
    
    # Return formatted string
    return f"{size:.{precision}f} {unit}"


def is_valid_pdf(file_path: str) -> bool:
    """
    Check if a file is a valid PDF.
    
    Args:
        file_path (str): Path to file to validate
    
    Returns:
        bool: True if valid PDF, False otherwise
    
    Performs basic validation:
    - File exists
    - Has .pdf extension
    - Is readable
    - Is not empty
    """
    try:
        # Check file exists
        if not os.path.exists(file_path):
            return False
        
        # Check extension
        if not file_path.lower().endswith('.pdf'):
            return False
        
        # Check file is not empty
        if os.path.getsize(file_path) == 0:
            return False
        
        # Check file is readable
        if not os.access(file_path, os.R_OK):
            return False
        
        return True
    
    except Exception:
        return False


# Initialize output directory on module load
ensure_output_directory()
