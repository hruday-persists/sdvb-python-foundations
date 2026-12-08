from brick3 import save_records

from brick3_5 import sum_category_sales

def export_category_summary(csv_path: str, json_path: str, categories: list) -> list:
    summary = []
    for category in categories: 
        total = sum_category_sales(csv_path, category)
        summary.append({"category": category, "total": total})
    save_records(json_path, summary)
    return summary
if __name__ == "__main__":
    report = export_category_summary("sales.csv", "summary.json", ["cricket", "football", "tennis"])
    print(report)
    grand_total = sum(item["total"] for item in report)
    print(f"Grand Total: {grand_total}")