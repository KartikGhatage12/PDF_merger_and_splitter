"""
PDF Core Operations Module
==========================
This module provides core functionality for PDF manipulation including:
- Merging multiple PDF files into a single document
- Splitting PDF files into individual pages or custom ranges
- Validating PDF files and extracting metadata

Author: PDF Utility Team
Version: 1.0
"""

import os
from typing import List, Optional, Tuple
from PyPDF2 import PdfMerger, PdfReader, PdfWriter


class PDFProcessor:
    """
    Main class for handling PDF operations.
    
    This class provides methods to merge and split PDF files efficiently.
    It includes error handling and validation for robust operation.
    """
    
    def __init__(self):
        """Initialize the PDFProcessor instance."""
        self.merger = PdfMerger()
        self.last_error = None
    
    def merge_pdfs(self, pdf_files: List[str], output_path: str, 
                   verbose: bool = True) -> Tuple[bool, str]:
        """
        Merge multiple PDF files into a single document.
        
        Args:
            pdf_files (List[str]): List of paths to PDF files to merge
            output_path (str): Path where the merged PDF will be saved
            verbose (bool): If True, print progress messages
        
        Returns:
            Tuple[bool, str]: (Success status, Message)
        
        Example:
            >>> processor = PDFProcessor()
            >>> success, msg = processor.merge_pdfs(
            ...     ['file1.pdf', 'file2.pdf'], 
            ...     'merged.pdf'
            ... )
        """
        try:
            # Validate that we have at least 2 PDFs to merge
            if len(pdf_files) < 2:
                return False, "Please provide at least 2 PDF files to merge"
            
            # Reinitialize merger for fresh operation
            self.merger = PdfMerger()
            
            # Iterate through each PDF file and validate before merging
            for i, pdf_file in enumerate(pdf_files, 1):
                if verbose:
                    print(f"Processing file {i}/{len(pdf_files)}: {pdf_file}")
                
                # Check if file exists
                if not os.path.exists(pdf_file):
                    return False, f"File not found: {pdf_file}"
                
                # Check if file is actually a PDF
                if not pdf_file.lower().endswith('.pdf'):
                    return False, f"Not a PDF file: {pdf_file}"
                
                try:
                    # Attempt to read the PDF to validate it
                    with open(pdf_file, 'rb') as f:
                        reader = PdfReader(f)
                        # Verify the file has at least one page
                        if len(reader.pages) == 0:
                            return False, f"PDF file is empty: {pdf_file}"
                    
                    # Append the valid PDF to the merger
                    self.merger.append(pdf_file)
                    if verbose:
                        print(f"  ✓ Added {os.path.basename(pdf_file)}")
                
                except Exception as e:
                    return False, f"Error reading PDF {pdf_file}: {str(e)}"
            
            # Write the merged PDF to output path
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            with open(output_path, 'wb') as output_file:
                self.merger.write(output_file)
            
            self.merger.close()
            
            if verbose:
                print(f"\n✓ Successfully merged {len(pdf_files)} PDFs")
                print(f"Output saved to: {output_path}")
            
            return True, f"Successfully merged {len(pdf_files)} PDFs to {output_path}"
        
        except Exception as e:
            self.last_error = str(e)
            return False, f"Merge operation failed: {str(e)}"
    
    def split_pdf(self, input_pdf: str, output_dir: str, 
                  pages: Optional[List[int]] = None,
                  verbose: bool = True) -> Tuple[bool, str]:
        """
        Split a PDF file into individual pages or custom page ranges.
        
        Args:
            input_pdf (str): Path to the PDF file to split
            output_dir (str): Directory where split PDFs will be saved
            pages (Optional[List[int]]): Specific pages to extract (1-indexed).
                                        If None, splits all pages individually
            verbose (bool): If True, print progress messages
        
        Returns:
            Tuple[bool, str]: (Success status, Message)
        
        Example:
            >>> processor = PDFProcessor()
            >>> # Split all pages
            >>> success, msg = processor.split_pdf('input.pdf', 'output/')
            >>> 
            >>> # Split specific pages (1, 2, 5)
            >>> success, msg = processor.split_pdf(
            ...     'input.pdf', 'output/', 
            ...     pages=[1, 2, 5]
            ... )
        """
        try:
            # Validate input file exists
            if not os.path.exists(input_pdf):
                return False, f"Input file not found: {input_pdf}"
            
            # Validate it's a PDF
            if not input_pdf.lower().endswith('.pdf'):
                return False, "Input file must be a PDF"
            
            # Create output directory if it doesn't exist
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # Open and read the PDF file
            try:
                with open(input_pdf, 'rb') as pdf_file:
                    reader = PdfReader(pdf_file)
                    total_pages = len(reader.pages)
                    
                    # Validate page count
                    if total_pages == 0:
                        return False, "PDF file has no pages"
                    
                    # Determine which pages to extract
                    if pages is None:
                        # Extract all pages individually
                        pages_to_extract = list(range(1, total_pages + 1))
                    else:
                        # Validate requested pages
                        for page_num in pages:
                            if page_num < 1 or page_num > total_pages:
                                return False, f"Page {page_num} out of range (1-{total_pages})"
                        pages_to_extract = pages
                    
                    if verbose:
                        print(f"PDF contains {total_pages} pages")
                        print(f"Extracting {len(pages_to_extract)} page(s)...")
                    
                    # Extract each requested page to a separate file
                    for idx, page_num in enumerate(pages_to_extract, 1):
                        # Create a new PDF with single page
                        writer = PdfWriter()
                        writer.add_page(reader.pages[page_num - 1])
                        
                        # Generate output filename
                        base_name = os.path.splitext(os.path.basename(input_pdf))[0]
                        output_file = os.path.join(
                            output_dir, 
                            f"{base_name}_page_{page_num}.pdf"
                        )
                        
                        # Write the page to file
                        with open(output_file, 'wb') as out:
                            writer.write(out)
                        
                        if verbose:
                            print(f"  ✓ Extracted page {page_num} → {os.path.basename(output_file)}")
                    
                    if verbose:
                        print(f"\n✓ Successfully split PDF into {len(pages_to_extract)} file(s)")
                    
                    return True, f"Successfully extracted {len(pages_to_extract)} page(s)"
            
            except Exception as e:
                return False, f"Error reading PDF: {str(e)}"
        
        except Exception as e:
            self.last_error = str(e)
            return False, f"Split operation failed: {str(e)}"
    
    def get_pdf_info(self, pdf_path: str) -> Optional[dict]:
        """
        Extract metadata and information from a PDF file.
        
        Args:
            pdf_path (str): Path to the PDF file
        
        Returns:
            Optional[dict]: Dictionary containing PDF metadata or None if error
        
        Example:
            >>> processor = PDFProcessor()
            >>> info = processor.get_pdf_info('document.pdf')
            >>> print(f"Pages: {info['pages']}")
        """
        try:
            if not os.path.exists(pdf_path):
                return None
            
            with open(pdf_path, 'rb') as pdf_file:
                reader = PdfReader(pdf_file)
                
                # Extract metadata
                metadata = reader.metadata
                
                return {
                    'filename': os.path.basename(pdf_path),
                    'pages': len(reader.pages),
                    'author': metadata.author if metadata else 'Unknown',
                    'title': metadata.title if metadata else 'Unknown',
                    'file_size_mb': round(os.path.getsize(pdf_path) / (1024 * 1024), 2)
                }
        
        except Exception as e:
            self.last_error = str(e)
            return None
