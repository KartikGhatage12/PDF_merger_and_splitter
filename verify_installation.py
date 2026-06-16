"""
PDF Utility - Installation Verification Script
==============================================
This script verifies that all dependencies and components are properly installed.

Run this script to check:
✓ Python version compatibility
✓ Required packages installed
✓ Module imports work
✓ File structure integrity
✓ Environment setup

Usage:
    python verify_installation.py
"""

import sys
import os
import subprocess
from pathlib import Path


class InstallationVerifier:
    """
    Verifies the installation of PDF Utility.
    
    Checks all dependencies and components needed for proper operation.
    """
    
    def __init__(self):
        """Initialize the verifier."""
        self.passed = 0
        self.failed = 0
        self.warnings = 0
    
    def print_section(self, title):
        """Print a section header."""
        print(f"\n{'='*60}")
        print(f"  {title}")
        print(f"{'='*60}")
    
    def check_pass(self, message):
        """Print a passing check."""
        print(f"  ✓ {message}")
        self.passed += 1
    
    def check_fail(self, message):
        """Print a failing check."""
        print(f"  ✗ {message}")
        self.failed += 1
    
    def check_warning(self, message):
        """Print a warning."""
        print(f"  ⚠ {message}")
        self.warnings += 1
    
    def verify_python_version(self):
        """Verify Python version is compatible."""
        self.print_section("Python Version Check")
        
        # Get version
        version = sys.version_info
        version_str = f"{version.major}.{version.minor}.{version.micro}"
        
        print(f"  Python version: {version_str}")
        
        # Check minimum version (3.7)
        if version.major >= 3 and version.minor >= 7:
            self.check_pass(f"Python {version.major}.{version.minor} is compatible")
        else:
            self.check_fail(f"Python {version.major}.{version.minor} is too old (need 3.7+)")
    
    def verify_dependencies(self):
        """Verify required packages are installed."""
        self.print_section("Dependency Check")
        
        dependencies = {
            "PyPDF2": "PDF processing",
            "tkinter": "GUI framework (built-in)"
        }
        
        for package, description in dependencies.items():
            try:
                if package == "tkinter":
                    # tkinter is built-in, try to import it
                    __import__("tkinter")
                else:
                    # Try to import other packages
                    module = __import__(package)
                    version = getattr(module, "__version__", "unknown")
                    self.check_pass(f"{package} ({version}) - {description}")
            
            except ImportError:
                if package == "tkinter":
                    self.check_warning(f"{package} not available (need to install for GUI)")
                else:
                    self.check_fail(f"{package} not installed - {description}")
    
    def verify_file_structure(self):
        """Verify project file structure."""
        self.print_section("File Structure Check")
        
        # Define required files and directories
        required_items = {
            "pdf_utility/core.py": "Core module",
            "pdf_utility/cli.py": "CLI module",
            "pdf_utility/gui.py": "GUI module",
            "pdf_utility/config.py": "Configuration module",
            "pdf_utility/__init__.py": "Package init",
            "main.py": "Main entry point",
            "requirements.txt": "Dependencies file",
            "README.md": "Documentation",
            "examples.py": "Usage examples",
        }
        
        for item_path, description in required_items.items():
            full_path = Path(item_path)
            if full_path.exists():
                self.check_pass(f"{item_path} - {description}")
            else:
                self.check_fail(f"{item_path} missing - {description}")
        
        # Check directories
        directories = ["pdf_utility", "output"]
        for directory in directories:
            if Path(directory).is_dir():
                self.check_pass(f"Directory: {directory}/")
            else:
                self.check_warning(f"Directory {directory}/ not found (will be created on first run)")
    
    def verify_imports(self):
        """Verify all modules can be imported."""
        self.print_section("Module Import Check")
        
        modules_to_import = [
            ("pdf_utility.core", "Core PDF processor"),
            ("pdf_utility.cli", "CLI interface"),
            ("pdf_utility.gui", "GUI interface"),
            ("pdf_utility.config", "Configuration"),
        ]
        
        for module_name, description in modules_to_import:
            try:
                __import__(module_name)
                self.check_pass(f"Successfully imported {module_name}")
            except ImportError as e:
                self.check_fail(f"Failed to import {module_name}: {e}")
            except Exception as e:
                self.check_fail(f"Error importing {module_name}: {e}")
    
    def verify_pdf_processor(self):
        """Verify PDFProcessor class functionality."""
        self.print_section("PDFProcessor Functionality Check")
        
        try:
            from pdf_utility.core import PDFProcessor
            
            # Create instance
            processor = PDFProcessor()
            self.check_pass("PDFProcessor instantiation successful")
            
            # Check methods exist
            required_methods = ["merge_pdfs", "split_pdf", "get_pdf_info"]
            for method in required_methods:
                if hasattr(processor, method):
                    self.check_pass(f"Method {method}() available")
                else:
                    self.check_fail(f"Method {method}() not found")
        
        except Exception as e:
            self.check_fail(f"PDFProcessor check failed: {e}")
    
    def verify_environment(self):
        """Verify environment setup."""
        self.print_section("Environment Setup Check")
        
        # Check output directory
        output_dir = Path("output")
        if output_dir.exists():
            self.check_pass("Output directory exists")
        else:
            try:
                output_dir.mkdir(exist_ok=True)
                self.check_pass("Output directory created")
            except Exception as e:
                self.check_warning(f"Could not create output directory: {e}")
        
        # Check working directory
        cwd = os.getcwd()
        self.check_pass(f"Working directory: {cwd}")
        
        # Check Python path
        if "pdf_utility" in sys.modules:
            self.check_pass("pdf_utility module in Python path")
        else:
            self.check_warning("pdf_utility module not yet loaded (loads on first use)")
    
    def print_summary(self):
        """Print verification summary."""
        self.print_section("Verification Summary")
        
        total = self.passed + self.failed
        
        print(f"\n  Passed:   {self.passed}")
        print(f"  Failed:   {self.failed}")
        print(f"  Warnings: {self.warnings}")
        print(f"  Total:    {total}")
        
        if self.failed == 0:
            print(f"\n  ✓ Installation verified successfully!")
            if self.warnings > 0:
                print(f"  ⚠ {self.warnings} warning(s) - see above for details")
            return True
        else:
            print(f"\n  ✗ Installation issues detected!")
            print(f"    Please fix the {self.failed} failure(s) above")
            return False
    
    def run_verification(self):
        """Run complete verification."""
        print("\n" + "="*60)
        print("  PDF Utility - Installation Verification")
        print("="*60)
        
        # Run all checks
        self.verify_python_version()
        self.verify_dependencies()
        self.verify_file_structure()
        self.verify_imports()
        self.verify_pdf_processor()
        self.verify_environment()
        
        # Print summary and return result
        success = self.print_summary()
        
        return success


def main():
    """Main entry point."""
    try:
        verifier = InstallationVerifier()
        success = verifier.run_verification()
        
        print("\n")
        
        if success:
            print("  Next steps:")
            print("    1. Start GUI:  python main.py")
            print("    2. Start CLI:  python main.py --cli")
            print("    3. Run tests:  python verify_installation.py")
            print("    4. View docs:  Open README.md in editor")
            print("\n")
            sys.exit(0)
        else:
            print("  Please fix the issues above before running the application.")
            print("\n")
            sys.exit(1)
    
    except Exception as e:
        print(f"\nError during verification: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
