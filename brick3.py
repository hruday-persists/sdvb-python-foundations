# #Count_file_stats

# # def count_file_stats(filepath: str) -> dict:
# #     try :
            
# #         line_count = 0
# #         word_count = 0
# #         with open(filepath,'r') as f:
# #             for line in f:
# #                 line_count+=1
# #                 word_count += len(line.split())
            
# #         return {'lines' : line_count , 'words' : word_count}
# #     except FileNotFoundError:
# #         return {'lines' : 0, 'words' : 0}
# # print(count_file_stats("sample.txt"))    # {'lines': 4, 'words': 9}
# # print(count_file_stats("missing.txt"))   # {'lines': 0, 'words': 0}

import json
def save_records(filepath: str,records:list)->bool:
    with open(filepath,'w') as f:
            json.dump(records,f,indent=2)
    return True

sample_records = [
    {"name": "Rohit", "score": 88},
    {"name": "Hardik", "score": 45},
    {"name": "Bumrah", "score": 95},
    {"name": "Tilak", "score": 60},
]

# print(save_records("scores.json", sample_records))  # True

def load_passing_records(filepath: str, min_score: int) -> list:
    try:
        with open(filepath,'r') as f:
            records = json.load(f)
        return [record for record in records if record["score"] >= min_score]
    except (FileNotFoundError, json.JSONDecodeError):
        return []
# print(load_passing_records("scores.json", 60))
# # [{'name': 'Rohit', 'score': 88}, {'name': 'Bumrah', 'score': 95}, {'name': 'Tilak', 'score': 60}]

# print(load_passing_records("scores.json", 99))
# # []

# print(load_passing_records("missing.json", 60))
# # []

# print(load_passing_records("bad.json", 60))
# # []