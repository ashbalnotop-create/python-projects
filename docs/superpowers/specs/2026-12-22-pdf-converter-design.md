# Design: Universal Document ↔ PDF Converter

**Date:** 2026-12-22
**Status:** Draft

## Intent
Build a web-based, "universal" document converter that focuses on high-fidelity bidirectional conversion between various file formats and PDF. The core user experience will be a modern, drag-and-drop web interface where users can upload files, select target formats, and download converted results.

## Why
Users frequently need to convert documents (Office, images, text) to PDF for distribution, or extract content from PDFs back into editable formats. Existing free tools often have file size limits, privacy concerns, or poor conversion quality. This project provides a local-first, high-performance solution.

## Goals
- **Bidirectional Conversion:** Support Office-to-PDF, Image-to-PDF, and PDF-to-Image/DOCX.
- **High Fidelity:** Use LibreOffice headless mode for accurate Office document rendering.
- **Modern UI:** Responsive drag-and-drop web interface with real-time feedback.
- **Async Processing:** Handle conversions in the background to keep the UI responsive.
- **Batch Support:** Allow multiple files to be uploaded and converted in sequence.

## Non-Goals
- **Advanced OCR:** This version will not focus on converting non-searchable scanned PDFs to text (though basic image extraction is included).
- **PDF Editing:** Tools for merging, splitting, or reordering PDF pages are out of scope for the initial release.

## Approaches
- **Approach 1: FastAPI + Custom Web UI (Selected)**
  - Why: Provides the best balance of performance (async) and UI control. Enables a specific "drag-and-drop" UX that feels native and fast.
- **Approach 2: Streamlit Dashboard**
  - Why Rejected: Limited UI customization for complex drag-and-drop interactions and batch handling.
- **Approach 3: Flask + Jinja**
  - Why Rejected: Synchronous by nature, making async file processing more complex to implement cleanly.

## The How

### Backend (Python)
- **Framework:** FastAPI for the API and static file serving.
- **File Management:** Unique UUID-based directories for each conversion task to prevent filename collisions.
- **Conversion Engines:**
  - **Office to PDF:** LibreOffice (`soffice`) headless command line.
  - **PDF to DOCX:** `pdf2docx` library.
  - **Images ↔ PDF:** `Pillow` and `PyMuPDF` (`fitz`).
  - **Markdown/HTML to PDF:** `WeasyPrint`.
- **Concurrency:** Python `asyncio` for non-blocking subprocess calls and file I/O.

### Frontend (HTML/JS)
- **Styling:** Tailwind CSS (via CDN for simplicity) for a modern look.
- **Interaction:** Vanilla JavaScript with the Drag and Drop API.
- **Communication:** `fetch` API for multipart/form-data uploads and status polling.

### Project Structure
```text
/
├── app.py              # FastAPI server & routes
├── converter.py        # Core conversion logic
├── requirements.txt    # Dependencies
├── static/             # Frontend assets
│   ├── index.html      # Main UI
│   ├── script.js       # Drag-and-drop logic
│   └── style.css       # Custom styles
└── uploads/            # Temporary storage for conversions
```

## Offline Desktop Mode
- **Architecture:** The same FastAPI backend wrapped into a cross-platform executable using `PyInstaller`.
- **Packaging:** Builds will be generated for Windows, macOS, and Linux.
- **UI:** The executable will launch a lightweight webview or simply open the user's default browser pointing to `http://localhost:port`, providing a "native app" feel without needing to manage a server separately.
- **Cross-Platform:** The core Python logic and conversion engines (where cross-platform) remain the same. Users will need to install LibreOffice on their machine, or I will explore bundling a portable version for the final executable.

## Constraints
- **LibreOffice Dependency:** Requires `soffice` to be in the system PATH.
- **Memory/CPU:** Large conversions (complex PDFs) may be CPU-intensive.
- **Packaging:** Generating cross-platform executables requires running `PyInstaller` on the specific host OS (or using specialized Docker containers).

## What's left to the builder
- Fine-tuning the specific command-line arguments for `soffice` for maximum fidelity.
- Designing the specific "success" state in the UI for downloading multiple converted files.
- Implementing a background cleanup task (using FastAPI `BackgroundTask`) to remove temporary files from the `uploads/` directory after a timeout.
- Setting reasonable file size limits (e.g., 100MB) to prevent server exhaustion.
- Setting up the `PyInstaller` configuration for Windows, macOS, and Linux to bundle the app as a standalone executable.
