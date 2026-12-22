# PDF Converter Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a web-based, universal document converter with offline desktop capability using FastAPI and LibreOffice.

**Architecture:** A FastAPI backend with modular conversion engines (LibreOffice, Pillow, PyMuPDF) and a responsive HTML5/Tailwind frontend. The backend will be packaged using PyInstaller for offline desktop support.

**Tech Stack:** Python 3.11+, FastAPI, LibreOffice, Tailwind CSS, PyInstaller.

**Spec:** [docs/superpowers/specs/2026-12-22-pdf-converter-design.md](docs/superpowers/specs/2026-12-22-pdf-converter-design.md)

## Global Constraints
- LibreOffice (soffice) 26.8.3.1 required for high-fidelity conversion.
- Maximum file size limit: 100MB.
- Must support Windows, macOS, and Linux via PyInstaller.

## Review Focus
1. Input file size > 100MB (Expect: 413 Payload Too Large error) - Task 3
2. Unsupported file extension (Expect: 400 Bad Request error) - Task 2
3. Concurrent uploads with same filename (Expect: UUID-based directory isolation) - Task 3
4. LibreOffice conversion timeout (Expect: Graceful error response) - Task 2
5. Missing `soffice` binary in path (Expect: Server startup error/warning) - Task 2

---

### Task 1: Project Setup and Scaffolding

**Files:**
- Create: `app.py`
- Create: `requirements.txt`
- Create: `converter.py`
- Create: `static/index.html`

**Interfaces:**
- Produces: Base directory structure and dependency list.

- [ ] **Step 1: Create virtual environment and `requirements.txt`**
- [ ] **Step 2: Create basic project skeleton**
- [ ] **Step 3: Commit**

### Task 2: Core Conversion Engine

**Files:**
- Modify: `converter.py`
- Test: `tests/test_converter.py`

**Interfaces:**
- Consumes: Files from `uploads/`
- Produces: `convert_to_pdf(input_path: str, target_format: str) -> str`

- [ ] **Step 1: Write failing test for `convert_to_pdf`**
- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Implement `convert_to_pdf` logic using `soffice`, `pdf2docx`, `Pillow`**
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

### Task 3: FastAPI Backend

**Files:**
- Modify: `app.py`
- Test: `tests/test_api.py`

**Interfaces:**
- Consumes: `converter.py`
- Produces: API endpoints `/upload`, `/status`, `/download`

- [ ] **Step 1: Write failing test for `/upload` endpoint**
- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Implement API endpoints with UUID directory isolation and `BackgroundTask` for cleanup**
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

### Task 4: Frontend UI

**Files:**
- Modify: `static/index.html`
- Modify: `static/script.js`
- Modify: `static/style.css`

**Interfaces:**
- Consumes: FastAPI endpoints

- [ ] **Step 1: Implement drag-and-drop HTML structure**
- [ ] **Step 2: Implement JS drag-and-drop logic with `fetch` API**
- [ ] **Step 3: Style with Tailwind CSS**
- [ ] **Step 4: Commit**

### Task 5: Offline Desktop Packaging

**Files:**
- Create: `packaging/pyinstaller_config.spec`

**Interfaces:**
- Consumes: `app.py` and `converter.py`

- [ ] **Step 1: Configure `PyInstaller` for cross-platform build**
- [ ] **Step 2: Verify desktop build locally**
- [ ] **Step 3: Commit**
