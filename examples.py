"""
PDF Utility - Usage Examples
============================
This file contains practical examples of how to use the PDF Utility library
in your own Python scripts and applications.

These examples demonstrate programmatic usage of the core PDF processing
functionality without using the CLI or GUI interfaces.
"""

# Example 1: Basic PDF Merging
# ============================
def example_basic_merge():
    """
    Merge two PDF files into a single document.
    
    This is the simplest use case: combining multiple PDFs.
    """
    from pdf_utility.core import PDFProcessor
    
    # Create processor instance
    processor = PDFProcessor()
    
    # Define files to merge
    pdf_files = [
        "sample_pdfs/document1.pdf",
        "sample_pdfs/document2.pdf"
    ]
    
    # Merge PDFs
    output_file = "output/merged_documents.pdf"
    success, message = processor.merge_pdfs(pdf_files, output_file)
    
    # Check result
    if success:
        print(f"✓ Merge successful: {message}")
    else:
        print(f"✗ Merge failed: {message}")


# Example 2: Advanced Merging with Validation
# ============================================
def example_advanced_merge():
    """
    Merge PDFs with comprehensive error checking and validation.
    
    This example shows best practices for production code.
    """
    from pdf_utility.core import PDFProcessor
    import os
    
    # Create processor instance
    processor = PDFProcessor()
    
    # Prepare list of PDFs to merge
    pdf_files = [
        "sample_pdfs/file1.pdf",
        "sample_pdfs/file2.pdf",
        "sample_pdfs/file3.pdf"
    ]
    
    # Validate all files exist before processing
    invalid_files = [f for f in pdf_files if not os.path.exists(f)]
    if invalid_files:
        print(f"Error: Files not found: {invalid_files}")
        return
    
    # Create output directory if needed
    output_dir = "output/merged_pdfs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Define output path
    output_file = os.path.join(output_dir, "combined.pdf")
    
    # Perform merge with feedback
    success, message = processor.merge_pdfs(pdf_files, output_file, verbose=True)
    
    if success:
        # Get file info after merge
        info = processor.get_pdf_info(output_file)
        print(f"\nMerged PDF created:")
        print(f"  Total pages: {info['pages']}")
        print(f"  File size: {info['file_size_mb']} MB")
    else:
        print(f"Merge operation failed: {message}")


# Example 3: Split All Pages
# ===========================
def example_split_all_pages():
    """
    Split a PDF into individual pages.
    
    This extracts every page of a PDF into separate files.
    """
    from pdf_utility.core import PDFProcessor
    
    processor = PDFProcessor()
    
    # Input PDF
    input_pdf = "sample_pdfs/large_document.pdf"
    
    # Output directory
    output_dir = "output/split_pages"
    
    # Split all pages (no specific pages specified)
    success, message = processor.split_pdf(
        input_pdf, 
        output_dir,
        pages=None,  # None means all pages
        verbose=True
    )
    
    if success:
        print(f"✓ {message}")
    else:
        print(f"✗ {message}")


# Example 4: Extract Specific Pages
# ==================================
def example_extract_specific_pages():
    """
    Extract specific page numbers from a PDF.
    
    This example extracts pages 1, 5, and 10 from a document.
    """
    from pdf_utility.core import PDFProcessor
    
    processor = PDFProcessor()
    
    # Input PDF
    input_pdf = "sample_pdfs/long_document.pdf"
    
    # Output directory
    output_dir = "output/extracted_pages"
    
    # Specific pages to extract (1-indexed)
    pages_to_extract = [1, 5, 10]
    
    # Perform extraction
    success, message = processor.split_pdf(
        input_pdf,
        output_dir,
        pages=pages_to_extract,
        verbose=True
    )
    
    if success:
        print(f"✓ Successfully extracted pages: {pages_to_extract}")
    else:
        print(f"✗ {message}")


# Example 5: Extract Page Range
# ==============================
def example_extract_page_range():
    """
    Extract a continuous range of pages from a PDF.
    
    This example shows how to create a range of page numbers
    and extract them from a PDF.
    """
    from pdf_utility.core import PDFProcessor
    
    processor = PDFProcessor()
    
    # Input PDF
    input_pdf = "sample_pdfs/book.pdf"
    
    # Output directory
    output_dir = "output/page_ranges"
    
    # Extract pages 10 through 20 (inclusive)
    start_page = 10
    end_page = 20
    pages_to_extract = list(range(start_page, end_page + 1))
    
    # Perform extraction
    success, message = processor.split_pdf(
        input_pdf,
        output_dir,
        pages=pages_to_extract,
        verbose=True
    )
    
    if success:
        print(f"✓ Extracted pages {start_page}-{end_page}")
    else:
        print(f"✗ {message}")


# Example 6: Get PDF Information
# ===============================
def example_get_pdf_info():
    """
    Retrieve and display metadata from a PDF file.
    
    This example shows how to get information about a PDF
    without modifying it.
    """
    from pdf_utility.core import PDFProcessor
    
    processor = PDFProcessor()
    
    # Target PDF
    pdf_file = "sample_pdfs/document.pdf"
    
    # Get PDF information
    info = processor.get_pdf_info(pdf_file)
    
    if info:
        print("PDF Information:")
        print(f"  Filename: {info['filename']}")
        print(f"  Pages: {info['pages']}")
        print(f"  Size: {info['file_size_mb']} MB")
        print(f"  Author: {info['author']}")
        print(f"  Title: {info['title']}")
    else:
        print("Could not read PDF file")


# Example 7: Batch Processing Multiple Folders
# =============================================
def example_batch_merge_folders():
    """
    Merge multiple PDFs from different folders.
    
    This example shows how to merge PDFs from various locations
    into a single file.
    """
    from pdf_utility.core import PDFProcessor
    import os
    
    processor = PDFProcessor()
    
    # Define source directories
    source_dirs = [
        "reports/2024_q1",
        "reports/2024_q2",
        "reports/2024_q3"
    ]
    
    # Collect all PDFs from directories
    all_pdfs = []
    for directory in source_dirs:
        if os.path.isdir(directory):
            for file in os.listdir(directory):
                if file.lower().endswith('.pdf'):
                    full_path = os.path.join(directory, file)
                    all_pdfs.append(full_path)
    
    # Sort for consistent ordering
    all_pdfs.sort()
    
    if not all_pdfs:
        print("No PDF files found")
        return
    
    # Merge all collected PDFs
    output_file = "output/all_reports_2024.pdf"
    success, message = processor.merge_pdfs(all_pdfs, output_file)
    
    if success:
        print(f"✓ Successfully merged {len(all_pdfs)} PDFs")
    else:
        print(f"✗ {message}")


# Example 8: Error Handling
# ==========================
def example_error_handling():
    """
    Demonstrate proper error handling in PDF operations.
    
    Shows how to catch and handle various error conditions.
    """
    from pdf_utility.core import PDFProcessor
    import os
    
    processor = PDFProcessor()
    
    try:
        # Non-existent file
        result = processor.merge_pdfs(
            ["nonexistent1.pdf", "nonexistent2.pdf"],
            "output/merged.pdf"
        )
        
        if not result[0]:  # Success flag is first element
            print(f"Error: {result[1]}")  # Error message is second element
    
    except FileNotFoundError as e:
        print(f"File error: {e}")
    
    except PermissionError as e:
        print(f"Permission error: {e}")
    
    except Exception as e:
        print(f"Unexpected error: {e}")


# Example 9: Using Configuration
# ===============================
def example_using_config():
    """
    Use the configuration module for paths and settings.
    
    This example shows how to leverage the config module
    for consistent paths and settings.
    """
    from pdf_utility.core import PDFProcessor
    from pdf_utility.config import (
        get_valid_pdf_files,
        OUTPUT_DIR,
        format_file_size
    )
    import os
    
    processor = PDFProcessor()
    
    # Get all PDFs from sample directory
    sample_dir = "sample_pdfs"
    pdf_files = get_valid_pdf_files(sample_dir)
    
    if len(pdf_files) < 2:
        print("Need at least 2 PDFs to merge")
        return
    
    # Use config OUTPUT_DIR for output
    output_file = os.path.join(OUTPUT_DIR, "merged_from_config.pdf")
    
    # Perform merge
    success, message = processor.merge_pdfs(pdf_files, output_file)
    
    if success:
        # Get info about output file
        info = processor.get_pdf_info(output_file)
        formatted_size = format_file_size(os.path.getsize(output_file))
        print(f"✓ Merge complete!")
        print(f"  Output: {output_file}")
        print(f"  Size: {formatted_size}")
        print(f"  Pages: {info['pages']}")


# Example 10: Processing Pipeline
# ================================
def example_processing_pipeline():
    """
    Create a complete processing pipeline combining multiple operations.
    
    This advanced example shows how to chain multiple PDF operations
    together in a real-world workflow.
    """
    from pdf_utility.core import PDFProcessor
    import os
    
    processor = PDFProcessor()
    
    # Step 1: Merge source PDFs
    print("Step 1: Merging source PDFs...")
    source_files = ["sample_pdfs/part1.pdf", "sample_pdfs/part2.pdf"]
    merged_file = "output/step1_merged.pdf"
    
    success, msg = processor.merge_pdfs(source_files, merged_file)
    if not success:
        print(f"Error in step 1: {msg}")
        return
    print(f"✓ {msg}")
    
    # Step 2: Extract specific pages from merged PDF
    print("\nStep 2: Extracting key pages...")
    extract_dir = "output/step2_extracted"
    pages_needed = [1, 2, 5, 10]  # Extract cover, intro, and key pages
    
    success, msg = processor.split_pdf(
        merged_file,
        extract_dir,
        pages=pages_needed
    )
    if not success:
        print(f"Error in step 2: {msg}")
        return
    print(f"✓ Extracted {len(pages_needed)} pages")
    
    # Step 3: Get final statistics
    print("\nStep 3: Final statistics...")
    info = processor.get_pdf_info(merged_file)
    print(f"✓ Pipeline complete!")
    print(f"  Merged file: {merged_file}")
    print(f"  Total pages: {info['pages']}")
    print(f"  Extracted: {len(pages_needed)} pages")
    print(f"  Output directory: {extract_dir}")


# Main function to run examples
# ==============================
if __name__ == "__main__":
    """
    Run example demonstrations.
    
    Uncomment the example you want to run.
    Note: Requires sample PDF files to be present.
    """
    
    print("PDF Utility - Usage Examples")
    print("=" * 50)
    print("\nAvailable examples:")
    print("1. Basic merge")
    print("2. Advanced merge with validation")
    print("3. Split all pages")
    print("4. Extract specific pages")
    print("5. Extract page range")
    print("6. Get PDF information")
    print("7. Batch merge from folders")
    print("8. Error handling")
    print("9. Using configuration")
    print("10. Processing pipeline")
    
    print("\nTo run an example, uncomment the corresponding line below:")
    print("(Note: This requires sample PDF files in the sample_pdfs/ directory)")
    
    # Uncomment the example you want to run:
    # example_basic_merge()
    # example_advanced_merge()
    # example_split_all_pages()
    # example_extract_specific_pages()
    # example_extract_page_range()
    # example_get_pdf_info()
    # example_batch_merge_folders()
    # example_error_handling()
    # example_using_config()
    # example_processing_pipeline()
