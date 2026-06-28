import re


def parse_lab_values(text: str) -> dict:
    """
    استخراج مقادیر آزمایش از متن OCR
    """

    patterns = {
        "WBC": r"WBC[\s:]*([0-9.]+)",
        "RBC": r"RBC[\s:]*([0-9.]+)",
        "Hemoglobin": r"(Hemoglobin|HGB)[\s:]*([0-9.]+)",
        "Cholesterol": r"Cholesterol[\s:]*([0-9.]+)",
        "Triglycerides": r"Triglycerides[\s:]*([0-9.]+)",
        "HDL": r"HDL[\s:]*([0-9.]+)",
        "Creatinine": r"Creatinine[\s:]*([0-9.]+)",
        "Urea": r"Urea[\s:]*([0-9.]+)",
    }

    results = {}

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            value = match.group(match.lastindex)
            try:
                results[key] = float(value)
            except:
                pass

    return results
