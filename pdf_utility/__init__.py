"""
PDF Utility Module - Initialization
====================================
Package initialization file for pdf_utility.

Makes the pdf_utility directory a Python package and exposes
the main classes and functions.
"""

from pdf_utility.core import PDFProcessor
from pdf_utility.cli import CLIInterface
from pdf_utility.gui import PDFUtilityGUI

__version__ = "1.0.0"
__author__ = "PDF Utility Team"
__all__ = ["PDFProcessor", "CLIInterface", "PDFUtilityGUI"]
