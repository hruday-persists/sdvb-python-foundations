# a = [1, 2, 2, 3, 4]
# b = [2, 3, 3, 5]

def common_unique(a,b)->set:
    a = set(a)
    b = set(b)

    intersection = a & b
    return intersection

print(common_unique([1, 2, 2, 3, 4],[2, 3, 3, 5]))



def high_squares(nums)->list:

    list_s = [n*n for n in nums if n>=5]
    return list_s

print(high_squares([2, 5, 3, 8, 1, 6]))
print(high_squares([-10, -5, 0, 4, 5]))
print(high_squares([]))


def parse_ints(raw_list) -> list:
    valid_ints = []

    for item in raw_list:
        try:
            num = int(item)
            valid_ints.append(num)
        except (ValueError,TypeError):
            pass
    return valid_ints

print(parse_ints(["85", "92", "bad", "78", None, "100"]))  # [85, 92, 78, 100]
print(parse_ints(["-5", "0", "abc", None]))                # [-5, 0]
print(parse_ints([]))                                      # []
