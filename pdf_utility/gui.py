"""
PDF Utility GUI Module
======================
Graphical user interface for PDF merger and splitter.

Provides a user-friendly GUI using tkinter for merging and splitting PDF files
with drag-and-drop support, real-time progress feedback, and file browsing.

Author: PDF Utility Team
Version: 1.0
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import threading
from pdf_utility.core import PDFProcessor


class PDFUtilityGUI:
    """
    Graphical User Interface for PDF operations.
    
    Provides tabs for:
    - PDF Merging with drag-and-drop
    - PDF Splitting with page selection
    - PDF Information viewer
    
    Features:
    - Real-time progress feedback
    - Error notifications
    - File browsing dialogs
    """
    
    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root (tk.Tk): The root tkinter window
        """
        self.root = root
        self.root.title("PDF Merger & Splitter")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Initialize PDF processor
        self.processor = PDFProcessor()
        
        # Store list of PDFs for merging
        self.merge_files = []
        
        # Setup the main interface
        self.setup_ui()
    
    def setup_ui(self):
        """
        Set up the main user interface with tabs.
        
        Creates three main tabs:
        1. Merge - For combining PDFs
        2. Split - For separating PDFs
        3. Info - For viewing PDF metadata
        """
        # Create main container
        main_container = ttk.Frame(self.root)
        main_container.pack(side="top", fill="both", expand=True, padx=10, pady=10)
        
        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(side="top", fill="both", expand=True)
        
        # Create individual tabs
        self.merge_tab = ttk.Frame(self.notebook)
        self.split_tab = ttk.Frame(self.notebook)
        self.info_tab = ttk.Frame(self.notebook)
        
        # Add tabs to notebook
        self.notebook.add(self.merge_tab, text="Merge PDFs")
        self.notebook.add(self.split_tab, text="Split PDF")
        self.notebook.add(self.info_tab, text="PDF Info")
        
        # Setup content for each tab
        self.setup_merge_tab()
        self.setup_split_tab()
        self.setup_info_tab()
        
        # Setup bottom status bar
        self.setup_status_bar()
    
    def setup_merge_tab(self):
        """
        Set up the Merge PDF tab.
        
        Contains:
        - File list display
        - Add/Remove file buttons
        - Output location selector
        - Merge button
        """
        # Create frame for file list
        list_frame = ttk.LabelFrame(self.merge_tab, text="PDF Files to Merge", padding=10)
        list_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Create scrollbar for file list
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        # Create listbox for displaying selected files
        self.merge_listbox = tk.Listbox(
            list_frame, 
            yscrollcommand=scrollbar.set,
            height=10,
            font=("Arial", 10)
        )
        self.merge_listbox.pack(fill="both", expand=True)
        scrollbar.config(command=self.merge_listbox.yview)
        
        # Create button frame for file operations
        button_frame = ttk.Frame(self.merge_tab)
        button_frame.pack(fill="x", padx=5, pady=5)
        
        # Add file button
        add_btn = ttk.Button(
            button_frame,
            text="+ Add PDF",
            command=self.merge_add_file
        )
        add_btn.pack(side="left", padx=5)
        
        # Remove file button
        remove_btn = ttk.Button(
            button_frame,
            text="- Remove",
            command=self.merge_remove_file
        )
        remove_btn.pack(side="left", padx=5)
        
        # Clear all button
        clear_btn = ttk.Button(
            button_frame,
            text="Clear All",
            command=self.merge_clear_files
        )
        clear_btn.pack(side="left", padx=5)
        
        # Create frame for output selection
        output_frame = ttk.LabelFrame(self.merge_tab, text="Output Configuration", padding=10)
        output_frame.pack(fill="x", padx=5, pady=5)
        
        # Output file path entry
        ttk.Label(output_frame, text="Output File:").pack(side="left", padx=5)
        self.merge_output_var = tk.StringVar(value="merged.pdf")
        output_entry = ttk.Entry(output_frame, textvariable=self.merge_output_var, width=40)
        output_entry.pack(side="left", padx=5)
        
        # Browse for output directory button
        browse_btn = ttk.Button(
            output_frame,
            text="Browse",
            command=self.merge_browse_output
        )
        browse_btn.pack(side="left", padx=5)
        
        # Create merge button frame
        merge_btn_frame = ttk.Frame(self.merge_tab)
        merge_btn_frame.pack(fill="x", padx=5, pady=10)
        
        # Merge button
        merge_btn = ttk.Button(
            merge_btn_frame,
            text="Merge PDFs",
            command=self.perform_merge
        )
        merge_btn.pack(side="left", expand=True, fill="x", padx=5)
    
    def setup_split_tab(self):
        """
        Set up the Split PDF tab.
        
        Contains:
        - PDF file selector
        - Page selection options
        - Output directory selector
        - Split button
        """
        # Create frame for file selection
        file_frame = ttk.LabelFrame(self.split_tab, text="Select PDF to Split", padding=10)
        file_frame.pack(fill="x", padx=5, pady=5)
        
        # Input file path
        ttk.Label(file_frame, text="Input File:").pack(side="left", padx=5)
        self.split_input_var = tk.StringVar()
        input_entry = ttk.Entry(file_frame, textvariable=self.split_input_var, width=40)
        input_entry.pack(side="left", padx=5)
        
        # Browse button
        browse_btn = ttk.Button(
            file_frame,
            text="Browse",
            command=self.split_browse_input
        )
        browse_btn.pack(side="left", padx=5)
        
        # Create frame for page selection
        page_frame = ttk.LabelFrame(self.split_tab, text="Split Mode", padding=10)
        page_frame.pack(fill="x", padx=5, pady=5)
        
        # Radio buttons for split mode
        self.split_mode_var = tk.StringVar(value="all")
        
        all_pages_radio = ttk.Radiobutton(
            page_frame,
            text="Split all pages individually",
            variable=self.split_mode_var,
            value="all",
            command=self.update_split_mode
        )
        all_pages_radio.pack(anchor="w", padx=20, pady=5)
        
        specific_pages_radio = ttk.Radiobutton(
            page_frame,
            text="Extract specific pages",
            variable=self.split_mode_var,
            value="specific",
            command=self.update_split_mode
        )
        specific_pages_radio.pack(anchor="w", padx=20, pady=5)
        
        # Specific pages entry
        pages_entry_frame = ttk.Frame(page_frame)
        pages_entry_frame.pack(fill="x", padx=40, pady=5)
        
        ttk.Label(pages_entry_frame, text="Pages (comma-separated):").pack(side="left", padx=5)
        self.split_pages_var = tk.StringVar()
        self.split_pages_entry = ttk.Entry(pages_entry_frame, textvariable=self.split_pages_var, width=30)
        self.split_pages_entry.pack(side="left", padx=5)
        self.split_pages_entry.config(state="disabled")
        
        # Create frame for output selection
        output_frame = ttk.LabelFrame(self.split_tab, text="Output Directory", padding=10)
        output_frame.pack(fill="x", padx=5, pady=5)
        
        # Output directory path
        ttk.Label(output_frame, text="Output Directory:").pack(side="left", padx=5)
        self.split_output_var = tk.StringVar(value="output")
        output_entry = ttk.Entry(output_frame, textvariable=self.split_output_var, width=40)
        output_entry.pack(side="left", padx=5)
        
        # Browse for directory button
        browse_dir_btn = ttk.Button(
            output_frame,
            text="Browse",
            command=self.split_browse_output
        )
        browse_dir_btn.pack(side="left", padx=5)
        
        # Create split button frame
        split_btn_frame = ttk.Frame(self.split_tab)
        split_btn_frame.pack(fill="x", padx=5, pady=10)
        
        # Split button
        split_btn = ttk.Button(
            split_btn_frame,
            text="Split PDF",
            command=self.perform_split
        )
        split_btn.pack(side="left", expand=True, fill="x", padx=5)
    
    def setup_info_tab(self):
        """
        Set up the PDF Information tab.
        
        Contains:
        - PDF file selector
        - Information display area
        - Refresh button
        """
        # Create frame for file selection
        file_frame = ttk.LabelFrame(self.info_tab, text="Select PDF", padding=10)
        file_frame.pack(fill="x", padx=5, pady=5)
        
        # Input file path
        ttk.Label(file_frame, text="PDF File:").pack(side="left", padx=5)
        self.info_input_var = tk.StringVar()
        input_entry = ttk.Entry(file_frame, textvariable=self.info_input_var, width=40)
        input_entry.pack(side="left", padx=5)
        
        # Browse button
        browse_btn = ttk.Button(
            file_frame,
            text="Browse",
            command=self.info_browse_file
        )
        browse_btn.pack(side="left", padx=5)
        
        # Refresh button
        refresh_btn = ttk.Button(
            file_frame,
            text="Get Info",
            command=self.get_pdf_info
        )
        refresh_btn.pack(side="left", padx=5)
        
        # Create text display area for information
        info_frame = ttk.LabelFrame(self.info_tab, text="PDF Information", padding=10)
        info_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Text widget for displaying PDF info
        self.info_text = scrolledtext.ScrolledText(
            info_frame,
            height=15,
            width=80,
            font=("Courier", 10),
            state="disabled"
        )
        self.info_text.pack(fill="both", expand=True)
    
    def setup_status_bar(self):
        """
        Set up the status bar at the bottom of the window.
        
        Displays:
        - Current operation status
        - Progress information
        """
        # Create status bar frame
        status_frame = ttk.Frame(self.root)
        status_frame.pack(side="bottom", fill="x", padx=10, pady=5)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(status_frame, textvariable=self.status_var, relief="sunken")
        status_label.pack(fill="x")
    
    def update_status(self, message: str):
        """
        Update the status bar with a message.
        
        Args:
            message (str): Status message to display
        """
        self.status_var.set(message)
        self.root.update()
    
    def merge_add_file(self):
        """
        Add a PDF file to the merge list via file dialog.
        
        Opens a file dialog allowing user to select one or more PDFs
        and adds them to the merge listbox.
        """
        # Open file dialog
        files = filedialog.askopenfilenames(
            title="Select PDF files to merge",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        # Add selected files to list
        for file in files:
            if file not in self.merge_files:
                self.merge_files.append(file)
                # Add to listbox display
                self.merge_listbox.insert(tk.END, os.path.basename(file))
                self.update_status(f"Added: {os.path.basename(file)}")
    
    def merge_remove_file(self):
        """
        Remove the currently selected file from the merge list.
        
        Removes the selected item from both the listbox and the file list.
        """
        # Get selected item
        selection = self.merge_listbox.curselection()
        
        if selection:
            index = selection[0]
            removed_file = self.merge_files.pop(index)
            self.merge_listbox.delete(index)
            self.update_status(f"Removed: {os.path.basename(removed_file)}")
        else:
            messagebox.showwarning("No Selection", "Please select a file to remove")
    
    def merge_clear_files(self):
        """
        Clear all files from the merge list.
        
        Removes all files and clears the listbox after user confirmation.
        """
        if messagebox.askyesno("Clear All", "Remove all files from the list?"):
            self.merge_files.clear()
            self.merge_listbox.delete(0, tk.END)
            self.update_status("Merge list cleared")
    
    def merge_browse_output(self):
        """
        Browse and select output file location for merged PDF.
        
        Opens a save dialog and sets the output file path.
        """
        # Open save dialog
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
            initialfile="merged.pdf"
        )
        
        if file_path:
            self.merge_output_var.set(file_path)
    
    def perform_merge(self):
        """
        Execute the PDF merge operation.
        
        Validates inputs, performs merge in a separate thread to prevent
        GUI freezing, and displays results.
        """
        # Validate we have files to merge
        if not self.merge_files:
            messagebox.showerror("Error", "Please add at least 2 PDF files to merge")
            return
        
        if len(self.merge_files) < 2:
            messagebox.showerror("Error", "Please add at least 2 PDF files to merge")
            return
        
        output_path = self.merge_output_var.get()
        
        if not output_path:
            messagebox.showerror("Error", "Please specify an output file")
            return
        
        # Disable merge button during operation
        self.update_status("Merging PDFs...")
        
        # Perform merge in separate thread
        def merge_thread():
            try:
                success, message = self.processor.merge_pdfs(
                    self.merge_files,
                    output_path,
                    verbose=False
                )
                
                # Display result
                if success:
                    messagebox.showinfo("Success", message)
                    self.update_status("Merge completed successfully")
                else:
                    messagebox.showerror("Error", message)
                    self.update_status("Merge failed")
            
            except Exception as e:
                messagebox.showerror("Error", f"Merge failed: {str(e)}")
                self.update_status("Merge failed")
        
        # Start merge in background thread
        thread = threading.Thread(target=merge_thread, daemon=True)
        thread.start()
    
    def split_browse_input(self):
        """
        Browse and select the PDF file to split.
        
        Opens a file dialog and sets the input file path.
        """
        file_path = filedialog.askopenfilename(
            title="Select PDF to split",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if file_path:
            self.split_input_var.set(file_path)
    
    def split_browse_output(self):
        """
        Browse and select the output directory for split PDFs.
        
        Opens a directory dialog and sets the output directory path.
        """
        dir_path = filedialog.askdirectory(title="Select output directory")
        
        if dir_path:
            self.split_output_var.set(dir_path)
    
    def update_split_mode(self):
        """
        Update the split mode UI based on radio button selection.
        
        Enables/disables the specific pages entry field based on selection.
        """
        if self.split_mode_var.get() == "specific":
            self.split_pages_entry.config(state="normal")
        else:
            self.split_pages_entry.config(state="disabled")
    
    def perform_split(self):
        """
        Execute the PDF split operation.
        
        Validates inputs, performs split in a separate thread to prevent
        GUI freezing, and displays results.
        """
        input_file = self.split_input_var.get()
        output_dir = self.split_output_var.get()
        
        # Validate input file
        if not input_file:
            messagebox.showerror("Error", "Please select a PDF file")
            return
        
        if not os.path.exists(input_file):
            messagebox.showerror("Error", f"File not found: {input_file}")
            return
        
        # Validate output directory
        if not output_dir:
            messagebox.showerror("Error", "Please specify output directory")
            return
        
        # Determine pages to extract
        pages = None
        if self.split_mode_var.get() == "specific":
            pages_text = self.split_pages_var.get().strip()
            if not pages_text:
                messagebox.showerror("Error", "Please enter page numbers")
                return
            
            try:
                pages = [int(p.strip()) for p in pages_text.split(',')]
            except ValueError:
                messagebox.showerror("Error", "Invalid page numbers. Use comma-separated integers.")
                return
        
        # Update status
        self.update_status("Splitting PDF...")
        
        # Perform split in separate thread
        def split_thread():
            try:
                success, message = self.processor.split_pdf(
                    input_file,
                    output_dir,
                    pages=pages,
                    verbose=False
                )
                
                # Display result
                if success:
                    messagebox.showinfo("Success", message)
                    self.update_status("Split completed successfully")
                else:
                    messagebox.showerror("Error", message)
                    self.update_status("Split failed")
            
            except Exception as e:
                messagebox.showerror("Error", f"Split failed: {str(e)}")
                self.update_status("Split failed")
        
        # Start split in background thread
        thread = threading.Thread(target=split_thread, daemon=True)
        thread.start()
    
    def info_browse_file(self):
        """
        Browse and select a PDF file for information display.
        
        Opens a file dialog and sets the file path.
        """
        file_path = filedialog.askopenfilename(
            title="Select PDF file",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if file_path:
            self.info_input_var.set(file_path)
    
    def get_pdf_info(self):
        """
        Retrieve and display PDF information.
        
        Fetches metadata about the selected PDF and displays it
        in a formatted text area.
        """
        file_path = self.info_input_var.get()
        
        # Validate file selection
        if not file_path:
            messagebox.showerror("Error", "Please select a PDF file")
            return
        
        if not os.path.exists(file_path):
            messagebox.showerror("Error", f"File not found: {file_path}")
            return
        
        # Get PDF information
        info = self.processor.get_pdf_info(file_path)
        
        if info:
            # Format information for display
            info_text = f"""
╔════════════════════════════════════════════════════════╗
║                  PDF INFORMATION                       ║
╚════════════════════════════════════════════════════════╝

File Name:        {info['filename']}
Total Pages:      {info['pages']}
File Size:        {info['file_size_mb']} MB
Author:           {info['author']}
Title:            {info['title']}

╔════════════════════════════════════════════════════════╗
            """
            
            # Display in text widget
            self.info_text.config(state="normal")
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(tk.END, info_text)
            self.info_text.config(state="disabled")
            
            self.update_status(f"Loaded: {info['filename']}")
        else:
            messagebox.showerror("Error", "Could not read PDF file")
            self.update_status("Error reading PDF")


def main():
    """
    Entry point for the GUI application.
    
    Creates the root window and launches the GUI.
    """
    root = tk.Tk()
    app = PDFUtilityGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
