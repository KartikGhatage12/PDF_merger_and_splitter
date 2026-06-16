"""
PDF Utility CLI Module
======================
Command-line interface for PDF merger and splitter.

Provides terminal-based operations for merging and splitting PDF files
with an interactive menu system and user-friendly prompts.

Author: PDF Utility Team
Version: 1.0
"""

import os
import sys
from typing import List
from pdf_utility.core import PDFProcessor


class CLIInterface:
    """
    Command-line interface for PDF operations.
    
    Provides an interactive menu-driven interface for PDF merging and splitting
    with input validation and error handling.
    """
    
    def __init__(self):
        """Initialize the CLI interface with a PDFProcessor instance."""
        self.processor = PDFProcessor()
        self.running = True
    
    def clear_screen(self):
        """
        Clear the terminal screen for better readability.
        Works on both Windows (cls) and Unix-like systems (clear).
        """
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title: str):
        """
        Print a formatted header for sections.
        
        Args:
            title (str): The title to display
        """
        print("\n" + "=" * 60)
        print(f"  {title.center(56)}")
        print("=" * 60)
    
    def print_menu(self):
        """Display the main menu options."""
        self.print_header("PDF Merger & Splitter")
        print("""
  1. Merge PDF Files
  2. Split PDF File
  3. Get PDF Information
  4. Exit
        """)
    
    def get_input(self, prompt: str, input_type=str):
        """
        Get and validate user input.
        
        Args:
            prompt (str): The prompt message to display
            input_type: The expected type of input (str, int, etc.)
        
        Returns:
            The validated user input
        """
        while True:
            try:
                user_input = input(prompt)
                
                # If int type is expected, convert and validate
                if input_type == int:
                    return int(user_input)
                
                return user_input
            
            except ValueError:
                print(f"  ✗ Invalid input. Please enter a valid {input_type.__name__}.")
            except KeyboardInterrupt:
                print("\n\n  Operation cancelled by user.")
                sys.exit(0)
    
    def get_file_list(self, prompt: str = "Enter PDF file path (or 'done' to finish): ") -> List[str]:
        """
        Collect a list of file paths from user input.
        
        Args:
            prompt (str): The prompt to display for each file
        
        Returns:
            List[str]: List of validated file paths
        
        This method validates that:
        - Each file exists
        - Each file is a PDF
        - At least one file is provided
        """
        files = []
        
        print("\n  Please provide PDF file paths (one per line):")
        print("  (Enter 'done' when finished)\n")
        
        while True:
            file_path = input(f"  File {len(files) + 1}: ").strip()
            
            # Check for completion signal
            if file_path.lower() == 'done':
                if len(files) == 0:
                    print("  ✗ Please provide at least one file.")
                    continue
                break
            
            # Validate file path is not empty
            if not file_path:
                print("  ✗ File path cannot be empty.")
                continue
            
            # Expand user home directory and relative paths
            expanded_path = os.path.expanduser(file_path)
            
            # Validate file exists
            if not os.path.exists(expanded_path):
                print(f"  ✗ File not found: {expanded_path}")
                continue
            
            # Validate it's a PDF file
            if not expanded_path.lower().endswith('.pdf'):
                print("  ✗ File must be a PDF (ends with .pdf)")
                continue
            
            # Add to list and provide feedback
            files.append(expanded_path)
            print(f"  ✓ Added: {os.path.basename(expanded_path)}")
        
        return files
    
    def merge_operation(self):
        """
        Handle the PDF merge operation.
        
        Guides user through:
        1. Selecting PDF files to merge
        2. Specifying output location
        3. Executing merge operation
        4. Displaying results
        """
        self.print_header("Merge PDF Files")
        
        # Get PDF files from user
        pdf_files = self.get_file_list()
        
        if not pdf_files:
            print("  ✗ No files selected.")
            return
        
        # Get output file path
        print("\n  Output Configuration:")
        output_path = self.get_input("  Enter output file path (e.g., merged.pdf): ", str).strip()
        
        # Validate and expand output path
        if not output_path:
            print("  ✗ Output path cannot be empty.")
            return
        
        output_path = os.path.expanduser(output_path)
        
        # Ensure output file has .pdf extension
        if not output_path.lower().endswith('.pdf'):
            output_path += '.pdf'
        
        # Create output directory if needed
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            try:
                os.makedirs(output_dir)
                print(f"  ✓ Created output directory: {output_dir}")
            except Exception as e:
                print(f"  ✗ Error creating directory: {e}")
                return
        
        # Perform merge operation
        print("\n  Processing...")
        success, message = self.processor.merge_pdfs(pdf_files, output_path, verbose=True)
        
        # Display results
        if success:
            print(f"\n  ✓ {message}")
        else:
            print(f"\n  ✗ {message}")
    
    def split_operation(self):
        """
        Handle the PDF split operation.
        
        Guides user through:
        1. Selecting a PDF to split
        2. Choosing split mode (all pages or specific pages)
        3. Specifying output directory
        4. Executing split operation
        5. Displaying results
        """
        self.print_header("Split PDF File")
        
        # Get input PDF file
        print("\n  Select PDF to split:")
        input_pdf = self.get_input("  Enter PDF file path: ", str).strip()
        
        # Validate input
        input_pdf = os.path.expanduser(input_pdf)
        if not os.path.exists(input_pdf):
            print(f"  ✗ File not found: {input_pdf}")
            return
        
        if not input_pdf.lower().endswith('.pdf'):
            print("  ✗ File must be a PDF")
            return
        
        # Get PDF info to show user
        info = self.processor.get_pdf_info(input_pdf)
        if info:
            print(f"\n  PDF Info:")
            print(f"    File: {info['filename']}")
            print(f"    Pages: {info['pages']}")
            print(f"    Size: {info['file_size_mb']} MB")
        
        # Ask if user wants specific pages or all pages
        print("\n  Split Mode:")
        print("    1. Split all pages individually")
        print("    2. Extract specific pages")
        mode = self.get_input("  Select mode (1 or 2): ", int)
        
        pages = None
        if mode == 2:
            # Get specific page numbers from user
            pages_input = self.get_input(
                "  Enter page numbers to extract (comma-separated, e.g., 1,3,5): ", 
                str
            )
            
            try:
                # Parse and validate page numbers
                pages = [int(p.strip()) for p in pages_input.split(',')]
                
                # Validate page numbers are positive
                if any(p < 1 for p in pages):
                    print("  ✗ Page numbers must be positive integers")
                    return
                
                # Check against PDF page count
                if info and any(p > info['pages'] for p in pages):
                    print(f"  ✗ PDF only has {info['pages']} pages")
                    return
            
            except ValueError:
                print("  ✗ Invalid page numbers. Please use comma-separated integers.")
                return
        
        # Get output directory
        output_dir = self.get_input(
            "\n  Enter output directory (default: ./output): ", 
            str
        ).strip()
        
        if not output_dir:
            output_dir = "output"
        
        output_dir = os.path.expanduser(output_dir)
        
        # Perform split operation
        print("\n  Processing...")
        success, message = self.processor.split_pdf(
            input_pdf, 
            output_dir, 
            pages=pages,
            verbose=True
        )
        
        # Display results
        if success:
            print(f"\n  ✓ {message}")
            print(f"  Output directory: {os.path.abspath(output_dir)}")
        else:
            print(f"\n  ✗ {message}")
    
    def info_operation(self):
        """
        Display information about a PDF file.
        
        Shows:
        - Number of pages
        - File size
        - Author and title metadata
        """
        self.print_header("Get PDF Information")
        
        # Get PDF file path from user
        pdf_path = self.get_input("  Enter PDF file path: ", str).strip()
        pdf_path = os.path.expanduser(pdf_path)
        
        # Validate file exists
        if not os.path.exists(pdf_path):
            print(f"  ✗ File not found: {pdf_path}")
            return
        
        # Extract and display PDF information
        info = self.processor.get_pdf_info(pdf_path)
        
        if info:
            print("\n  PDF Information:")
            print(f"    Filename: {info['filename']}")
            print(f"    Pages: {info['pages']}")
            print(f"    File Size: {info['file_size_mb']} MB")
            print(f"    Author: {info['author']}")
            print(f"    Title: {info['title']}")
        else:
            print("  ✗ Could not read PDF file.")
    
    def run(self):
        """
        Main CLI loop.
        
        Continuously displays menu and processes user selections
        until user chooses to exit.
        """
        while self.running:
            self.print_menu()
            
            # Get user choice
            choice = self.get_input("  Select an option (1-4): ", int)
            
            # Process user choice
            if choice == 1:
                self.merge_operation()
            elif choice == 2:
                self.split_operation()
            elif choice == 3:
                self.info_operation()
            elif choice == 4:
                print("\n  Thank you for using PDF Merger & Splitter!")
                print("  Goodbye!\n")
                self.running = False
            else:
                print("  ✗ Invalid option. Please select 1-4.")
            
            # Prompt to continue if not exiting
            if self.running:
                input("\n  Press Enter to continue...")


def main():
    """
    Entry point for the CLI application.
    
    Initializes and runs the command-line interface.
    Handles any unexpected errors with appropriate error messaging.
    """
    try:
        cli = CLIInterface()
        cli.run()
    except Exception as e:
        print(f"\n  ✗ An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
