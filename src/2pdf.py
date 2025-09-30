#!/usr/bin/env python3

import sys
import os
import subprocess
from pathlib import Path
import tempfile
import shutil

def check_dependencies():
    dependencies = {
        'pandoc': 'brew install pandoc',
        'xelatex': 'brew install --cask mactex-no-gui'
    }
    
    missing = []
    for cmd, install_cmd in dependencies.items():
        if shutil.which(cmd) is None:
            missing.append((cmd, install_cmd))
    
    if missing:
        print("Error: Missing required dependencies:")
        for cmd, install_cmd in missing:
            print(f"  - {cmd}: Install with '{install_cmd}'")
        sys.exit(1)

def convert_epub_to_pdf(input_path, output_path):
    input_file = Path(input_path)
    output_file = Path(output_path)
    
    if not input_file.exists():
        print(f"Error: Input file '{input_path}' not found")
        sys.exit(1)
    
    if not input_file.suffix.lower() == '.epub':
        print(f"Error: Input file must be an EPUB file (got '{input_file.suffix}')")
        sys.exit(1)
    
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    print(f"Converting '{input_file.name}' to PDF...")
    
    try:
        cmd = [
            'pandoc',
            str(input_file),
            '-o', str(output_file),
            '--pdf-engine=xelatex',
            '--toc',
            '--toc-depth=2',
            '--highlight-style=tango',
            '--wrap=auto',
            '--columns=80',
            '--variable', 'geometry:margin=1in',
            '--variable', 'fontsize=11pt',
            '--variable', 'documentclass=report',
            '--metadata', 'link-citations=true'
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"Error during conversion:")
            if result.stderr:
                print(result.stderr)
            sys.exit(1)
        
        print(f"Successfully converted to '{output_file}'")
        
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)

def main():
    if len(sys.argv) != 3:
        print("Usage: 2pdf <input.epub> <output.pdf>")
        sys.exit(1)
    
    check_dependencies()
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    convert_epub_to_pdf(input_path, output_path)

if __name__ == "__main__":
    main()