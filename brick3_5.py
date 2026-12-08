import csv

def sum_category_sales(filepath: str, target_category: str) -> int:
    total_amount = 0
    try:
        with open(filepath,'r',newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row['category'] == target_category:
                    try:
                        total_amount += int(row['amount'])
                    except ValueError:
                        continue
        return total_amount
    except FileNotFoundError:
        return 0
if __name__ == "__main__":
    print(sum_category_sales("sales.csv", "cricket"))    # 2900
    print(sum_category_sales("sales.csv", "football"))   # 4200
    print(sum_category_sales("sales.csv", "tennis"))     # 0
    print(sum_category_sales("missing.csv", "cricket"))  # 0