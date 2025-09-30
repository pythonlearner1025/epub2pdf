from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="2pdf",
    version="1.0.0",
    author="Minjune S.",
    description="A simple EPUB to PDF converter using Pandoc and XeLaTeX",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/2pdf",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: MacOS :: MacOS X",
        "Environment :: Console",
        "Topic :: Text Processing :: Markup :: LaTeX",
        "Topic :: Utilities",
    ],
    python_requires=">=3.6",
    install_requires=[],
    scripts=['src/2pdf.py'],
    entry_points={
        'console_scripts': [
            '2pdf=src.2pdf:main',
        ],
    },
)