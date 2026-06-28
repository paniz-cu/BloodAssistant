# ocr/lab_ocr.py
# Smart Lab Assistant - Mock OCR Module
# NOTE: In production version, this module can be replaced with real OCR (Tesseract/EasyOCR)

import os


def extract_text_from_image(image_path: str) -> str:
    """
    Simulated OCR text extraction.
    In real implementation, this would use Tesseract or EasyOCR.
    """

    filename = os.path.basename(image_path).lower()


    if "cbc" in filename:
        return """
        WBC: 6.1
        RBC: 4.9
        Hemoglobin: 13.8
        """

    elif "lipid" in filename:
        return """
        Cholesterol: 195
        Triglycerides: 150
        HDL: 48
        """

    elif "kidney" in filename:
        return """
        Creatinine: 1.2
        Urea: 32
        """

 
    return """
    WBC: 5.5
    RBC: 4.7
    Hemoglobin: 14.0
    """
