
import os
import subprocess
import uuid
from PIL import Image

class DocumentConverter:
    def __init__(self, upload_dir="uploads"):
        self.upload_dir = upload_dir
        os.makedirs(self.upload_dir, exist_ok=True)

    def convert_to_pdf(self, input_path: str, output_dir: str) -> str:
        """
        Converts supported documents/images to PDF.
        Supports:
        - Office documents (docx, pptx, xlsx, odt, etc.) via LibreOffice
        - Images (png, jpg, jpeg, webp) via Pillow
        - HTML/Markdown via WeasyPrint (if handled)
        """
        ext = os.path.splitext(input_path)[1].lower()
        base_name = os.path.splitext(os.path.basename(input_path))[0]
        output_pdf = os.path.join(output_dir, f"{base_name}.pdf")

        if ext in ['.png', '.jpg', '.jpeg', '.webp', '.bmp']:
            # Image to PDF using Pillow
            image = Image.open(input_path)
            if image.mode == 'RGBA':
                image = image.convert('RGB')
            image.save(output_pdf, "PDF", resolution=100.0)
            return output_pdf

        elif ext in ['.docx', '.doc', '.pptx', '.ppt', '.xlsx', '.xls', '.odt', '.ods', '.odp', '.txt', '.html']:
            # Office / text / HTML to PDF using LibreOffice headless
            try:
                cmd = ['soffice', '--headless', '--convert-to', 'pdf', '--outdir', output_dir, input_path]
                result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
                if result.returncode != 0:
                    raise RuntimeError(f"LibreOffice conversion failed: {result.stderr.decode('utf-8')}")
                return output_pdf
            except subprocess.TimeoutExpired:
                raise RuntimeError("Conversion timed out.")

        else:
            raise ValueError(f"Unsupported file extension: {ext}")
