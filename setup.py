"""
Setup Configuration for PDF Utility
====================================
Configuration for packaging and distribution of the PDF Utility.

This file allows the project to be installed as a package and distributed
via PyPI or other Python package repositories.

Usage:
    pip install -e .           # Install in development mode
    pip install .              # Install the package
    python setup.py sdist      # Create source distribution
    python setup.py bdist_wheel # Create wheel distribution
"""

from setuptools import setup, find_packages
import os

# Read the long description from README
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements from requirements.txt
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    # Package metadata
    name="pdf-merger-splitter",
    version="1.0.0",
    author="PDF Utility Team",
    author_email="team@pdfutility.local",
    description="Professional PDF merging and splitting utility with CLI and GUI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/pdf-utility",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/pdf-utility/issues",
        "Documentation": "https://github.com/yourusername/pdf-utility#readme",
        "Source Code": "https://github.com/yourusername/pdf-utility",
    },
    
    # Package discovery
    packages=find_packages(),
    
    # Python version requirement
    python_requires=">=3.7",
    
    # Dependencies
    install_requires=requirements,
    
    # Entry points for command-line scripts
    entry_points={
        "console_scripts": [
            "pdf-utility=pdf_utility.cli:main",
            "pdf-gui=pdf_utility.gui:main",
        ],
    },
    
    # Additional package data
    include_package_data=True,
    package_data={
        "pdf_utility": [],
    },
    
    # Classifiers for PyPI
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "Intended Audience :: Developers",
        "Topic :: Office/Business",
        "Topic :: Multimedia",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    
    # Keywords for search
    keywords="pdf merge split utility tool",
    
    # License
    license="MIT",
    
    # Additional metadata
    zip_safe=False,
)
