# core/analyzer.py

import json
from pathlib import Path


class LabAnalyzer:

    def __init__(self):

        base_dir = Path(__file__).resolve().parent.parent
        db_file = base_dir / "database" / "lab_tests.json"

        if not db_file.exists():
            raise FileNotFoundError(f"lab_tests.json پیدا نشد → {db_file}")

        with open(db_file, "r", encoding="utf-8") as f:
            self.lab_db = json.load(f)


    def analyze_single(self, test_name, value, gender="مرد"):

        test_info = self.lab_db.get(test_name)

        if not test_info:
            return {
                "test": test_name,
                "value": value,
                "normal_low": "-",
                "normal_high": "-",
                "unit": "",
                "status": "Unknown",
                "summary": "اطلاعاتی برای این آزمایش در دیتابیس وجود ندارد",
                "tips": ""
            }

 
        normal_range = test_info.get("normal_range")

        if isinstance(normal_range, dict):
            normal_low, normal_high = normal_range.get(gender, (0, 0))
        else:
            normal_low, normal_high = normal_range

     
        if value < normal_low:
            status = "Low"
        elif value > normal_high:
            status = "High"
        else:
            status = "Normal"

        return {
            "test": test_name,
            "value": value,
            "normal_low": normal_low,
            "normal_high": normal_high,
            "unit": test_info.get("unit", ""),
            "status": status,
            "summary": test_info.get("summary", ""),
            "tips": test_info.get("tips", "")
        }


    def analyze(self, results_dict, gender="مرد"):

        analyzed = []
        abnormal_count = 0

        for test, value in results_dict.items():

            result = self.analyze_single(test, value, gender)
            analyzed.append(result)

            if result["status"] in ("High", "Low"):
                abnormal_count += 1

        health_score = self.calculate_health_score(analyzed)

        return {
            "items": analyzed,
            "abnormal_count": abnormal_count,
            "health_score": health_score
        }


    def calculate_health_score(self, items):

        score = 100

        for r in items:

            if r["status"] == "High":
                score -= 10

            elif r["status"] == "Low":
                score -= 7

        score = max(score, 0)

        return score


def analyze_lab_results(
    results_dict,
    gender="مرد",
    name="کاربر",
    age=0
):

    analyzer = LabAnalyzer()

    result = analyzer.analyze(results_dict, gender)

    result["user"] = {
        "name": name,
        "age": age,
        "gender": gender
    }

    return result
