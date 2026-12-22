# Universal Document ↔ PDF Converter

A cross-platform web application for converting documents, images, and text files to PDF (and vice versa), with offline desktop support.

## Features

- **Drag-and-drop web UI** — Modern responsive interface built with Tailwind CSS
- **Universal conversion** — Office docs (DOCX, PPTX, XLSX), images (PNG, JPG, WEBP), text/HTML/Markdown
- **High fidelity** — Uses LibreOffice headless for accurate Office document rendering
- **Async processing** — Non-blocking conversions with progress feedback
- **Offline desktop app** — Packaged with PyInstaller for Windows, macOS, and Linux
- **Privacy-first** — Runs entirely locally, no file uploads to external services

## Requirements

- **Python 3.11+**
- **LibreOffice** (must be in system PATH as `soffice`)
  - Linux: `sudo dnf install libreoffice` / `sudo apt install libreoffice`
  - macOS: `brew install --cask libreoffice`
  - Windows: Download from [libreoffice.org](https://www.libreoffice.org/download/download/)

## Quick Start (Web Server)

```bash
# Clone or navigate to the project
cd /path/to/pdf-converter

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
```

Open your browser to **http://localhost:8000**

## Usage

1. **Drag and drop** files onto the upload zone, or click to browse
2. **Supported formats**: `.docx`, `.doc`, `.pptx`, `.ppt`, `.xlsx`, `.xls`, `.odt`, `.ods`, `.odp`, `.txt`, `.html`, `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`
3. Click **"Convert to PDF"**
4. Download the resulting PDF via the provided link

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Web UI |
| POST | `/api/convert` | Upload file, returns download URL |
| GET | `/api/download/{task_id}/{filename}` | Download converted PDF |

## Offline Desktop Build

Creates a standalone executable for distribution.

```bash
# Install PyInstaller
pip install pyinstaller

# Build (run on each target OS for cross-platform builds)
pyinstaller packaging/pdf_converter.spec

# Executable will be in dist/pdf_converter/
```

The executable launches a local server and opens the browser automatically.

## Project Structure

```
├── app.py                      # FastAPI server
├── converter.py                # Core conversion engine
├── requirements.txt            # Python dependencies
├── packaging/
│   └── pdf_converter.spec      # PyInstaller config
├── static/
│   ├── index.html              # Main UI
│   ├── script.js               # Frontend logic
│   └── style.css               # Custom styles
├── tests/
│   └── test_converter.py       # Unit tests
└── docs/
    ├── superpowers/specs/...   # Design document
    └── superpowers/plans/...   # Implementation plan
```

## Supported Conversions

| Source Format | → | Target |
|---------------|---|--------|
| DOCX, DOC, PPTX, PPT, XLSX, XLS, ODT, ODS, ODP | → | PDF |
| PNG, JPG, JPEG, WEBP, BMP | → | PDF |
| TXT, HTML, Markdown | → | PDF (via WeasyPrint) |
| PDF | → | DOCX (via pdf2docx) |

## Limits

- **Max file size**: 100 MB
- **Conversion timeout**: 60 seconds per file
- **Auto-cleanup**: Temporary files removed after 30 minutes

## Testing

```bash
# Run unit tests
python -m pytest tests/test_converter.py -v
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `soffice` not found | Install LibreOffice and ensure it's in PATH |
| Import errors | Run `pip install -r requirements.txt` in venv |
| Large file fails | Check 100MB limit in `app.py` |
| Permission denied (Linux) | Ensure uploads/ directory is writable |

## License

MIT License — Free for personal and commercial use.