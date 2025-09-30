# 2pdf - EPUB to PDF Converter

A simple command-line tool to convert EPUB files to PDF format using Pandoc and XeLaTeX.

## ⚠️ Compatibility Warning

This tool has only been tested on **macOS with Apple Silicon M3 Max**. Compatibility with other systems is not guaranteed.

## Prerequisites

Before using 2pdf, you need to install the following dependencies:

### Required Dependencies

1. **Pandoc** - Universal document converter
   ```bash
   brew install pandoc
   ```

2. **MacTeX** - LaTeX distribution for macOS (includes XeLaTeX)
   ```bash
   brew install --cask mactex-no-gui
   ```
   
   Note: MacTeX is a large download (~4GB). The `mactex-no-gui` version excludes the GUI applications to save space.

## Installation

### From Source

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/2pdf.git
   cd 2pdf
   ```

2. Install using pip (recommended):
   ```bash
   pip install -e .
   ```
   
   Or manually:
   ```bash
   chmod +x 2pdf
   cp 2pdf ~/bin/  # or any directory in your PATH
   ```

### Alternative: Direct Script Installation

If you prefer not to use pip, you can install the script directly:

1. Copy the executable to your PATH:
   ```bash
   cp 2pdf /usr/local/bin/
   # Or to your personal bin directory:
   cp 2pdf ~/bin/
   ```

2. Or add the repository to your PATH in `~/.zshrc`:
   ```bash
   echo 'export PATH="'$(pwd)':$PATH"' >> ~/.zshrc
   source ~/.zshrc
   ```

## Project Structure

```
2pdf/
├── 2pdf              # Executable wrapper script
├── src/              # Source code directory
│   ├── __init__.py
│   └── 2pdf.py       # Main conversion script
├── setup.py          # Python package setup
├── requirements.txt  # Python dependencies (none required)
├── README.md         # This file
├── LICENSE           # MIT License
└── .gitignore        # Git ignore file
```

## Usage

```bash
2pdf <input.epub> <output.pdf>
```

### Examples

Convert a book in the current directory:
```bash
2pdf "My Book.epub" "My Book.pdf"
```

Convert with full paths:
```bash
2pdf "/Users/username/Downloads/book.epub" "/Users/username/Documents/book.pdf"
```

## Features

- Converts EPUB files to PDF with proper formatting
- Generates table of contents automatically
- Handles Unicode characters using XeLaTeX
- Preserves document structure with chapter breaks
- Syntax highlighting for code blocks
- Configurable margins and font size

## Troubleshooting

### Unicode Character Errors
The tool uses XeLaTeX instead of pdfLaTeX to handle Unicode characters properly. If you still encounter issues, make sure MacTeX is properly installed.

### Missing Dependencies
The tool will check for required dependencies and provide installation instructions if any are missing.

### Large Files
For very large EPUB files, the conversion may take several minutes. The tool will show progress during conversion.

## Technical Details

- **PDF Engine:** XeLaTeX (for better Unicode support)
- **Document Class:** Report (for proper chapter formatting)
- **Default Settings:**
  - Font size: 11pt
  - Margins: 1 inch on all sides
  - Table of contents depth: 2 levels
  - Syntax highlighting style: Tango

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Created for personal EPUB to PDF conversion needs on macOS.