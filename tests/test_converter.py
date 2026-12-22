import os
import pytest
from converter import DocumentConverter
from PIL import Image

def test_image_to_pdf(tmp_path):
    # Create a dummy image
    img_path = tmp_path / "test.png"
    img = Image.new('RGB', (100, 100), color='red')
    img.save(img_path)

    converter = DocumentConverter(upload_dir=str(tmp_path))
    output_pdf = converter.convert_to_pdf(str(img_path), str(tmp_path))

    assert os.path.exists(output_pdf)
    assert output_pdf.endswith(".pdf")

def test_unsupported_format(tmp_path):
    dummy_path = tmp_path / "test.unknown"
    dummy_path.write_text("dummy")

    converter = DocumentConverter(upload_dir=str(tmp_path))
    try:
        converter.convert_to_pdf(str(dummy_path), str(tmp_path))
        assert False, "Expected ValueError"
    except ValueError as e:
        assert "Unsupported file extension" in str(e)
