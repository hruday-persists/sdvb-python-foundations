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
    print(export_category_summary("sales.csv", "summary.json", ["cricket", "football", "tennis"]))  