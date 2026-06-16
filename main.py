"""
PDF Merger & Splitter - Main Entry Point
=========================================
Unified entry point for CLI and GUI modes.

Usage:
    python main.py              # Launch GUI (default)
    python main.py --cli        # Launch command-line interface
    python main.py --help       # Show help information

This script provides an easy way to launch either the GUI or CLI version
of the PDF Merger & Splitter utility.
"""

import sys
import argparse
from pdf_utility.cli import main as cli_main
from pdf_utility.gui import main as gui_main


def parse_arguments():
    """
    Parse command-line arguments.
    
    Returns:
        argparse.Namespace: Parsed arguments
    
    Supported arguments:
        --cli       : Launch command-line interface
        --gui       : Launch graphical interface (default)
        --help, -h  : Show help message
    """
    parser = argparse.ArgumentParser(
        description="PDF Merger & Splitter - Merge and split PDF files with ease",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py              # Launch GUI interface
  python main.py --cli        # Launch CLI interface
  python main.py --gui        # Explicitly launch GUI

For more information, visit: https://github.com/yourrepo/pdf-utility
        """
    )
    
    # Add interface selection argument
    parser.add_argument(
        '--cli',
        action='store_true',
        help='Launch command-line interface'
    )
    
    parser.add_argument(
        '--gui',
        action='store_true',
        help='Launch graphical interface (default)'
    )
    
    # Add version information
    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )
    
    return parser.parse_args()


def main():
    """
    Main entry point.
    
    Determines whether to launch CLI or GUI based on arguments
    and launches the appropriate interface.
    
    Default behavior:
        - If no arguments: Launch GUI
        - If --cli: Launch CLI
        - If --gui: Launch GUI
    """
    try:
        # Parse command-line arguments
        args = parse_arguments()
        
        # Determine which interface to launch
        if args.cli:
            # Launch CLI interface
            print("Launching PDF Merger & Splitter CLI...")
            cli_main()
        else:
            # Launch GUI interface (default)
            print("Launching PDF Merger & Splitter GUI...")
            gui_main()
    
    except KeyboardInterrupt:
        # Handle user interruption (Ctrl+C)
        print("\n\nApplication terminated by user.")
        sys.exit(0)
    
    except Exception as e:
        # Handle unexpected errors
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
