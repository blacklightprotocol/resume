# Chris Kirkpatrick — Resume Generator

A Python script that generates a clean, professional one-page PDF resume using the [ReportLab](https://www.reportlab.com/) library.

## Features

- Single-page PDF output
- Sidebar layout with Certifications, Education, and Technical Skills
- Minimal color scheme — navy accents on white background
- Easy to update and regenerate

## Requirements

- Python 3.x
- ReportLab (see `requirements.txt`)

## Installation

```bash
# Clone the repo
git clone git@github.com:blacklightprotocol/resume.git
cd resume

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python3 resume_v4.py
```

This will generate `resume_v4.pdf` in the same directory.

## Versioning

Each iteration of the resume is saved as a new numbered version (e.g. `resume_v4.py`, `resume_v5.py`) so previous versions are always accessible for comparison.

| Version | Notes |
|---------|-------|
| v4 | Current version — sidebar layout, minimal color, AI & Automation skills added |

## Stack

- **Language:** Python 3
- **PDF Library:** ReportLab
- **Output:** Letter size (8.5" x 11"), single page

## Author

Chris Kirkpatrick
[blacklightprotocol.com](https://blacklightprotocol.com) · [github.com/blacklightprotocol](https://github.com/blacklightprotocol)
