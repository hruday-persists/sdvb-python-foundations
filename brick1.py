# # Managers  = {'name' : 'jose Mourinho','age' : 65 , 'Clubs_Managed' : ['Porto , chelsea, inter, RMFC , chelsea, united,spurs,roma,fenerbahnce,benefica,RMFC']}

# # Managers.update({'name' : 'guardiola' , 'age' : 56 ,'Clubs_Managed' : ['Barcelona' , 'Bayern' , 'Man City'] , 'Trophies won' : 'UCL,Bundesliga,premiere league,La liga'})

# # #print(Managers.get('Nationality','Not Avaliable'))

# # for key,value in Managers.items() :
# #     print(f"{key} : {value}")

# # def hello_func(greeting,name='you') :
# #     return f'{greeting} , {name}'


# # def Managers_info(*args,**kwargs):
# #     print(args)
# #     print(kwargs)

# # Names = ['PSG' , 'LFC' , 'Madrid','Barcelona']
# # info = {'name' : 'Luis Enrique' , 'age' : 57}

# # Managers_info(*Names,**info)

# counts={}
# def count_frequency(arr):
#     for num in arr:
#         if num in counts:
#             counts[num]+=1
#         else:
#             counts[num] = 1
#     return counts
# cf = count_frequency([100, -5, 100, 0])

#crown_the_champion
# def most_freq(arr):
#     counts = count_frequency(arr)
#     max_count = 0
#     best_num = None
#     for num,freq in counts.items():
#         if freq>max_count :
#             max_count = freq
#             best_num = num
#     return best_num
# print(most_freq(arr=([100, -5, 100, 0])))




#group_by_club

def group_by_club(players):
    grouped = {}
    for player in players:
        club = player["club"]
        name = player["name"]
        if club in grouped:
            grouped[club].append(name)
        else:
            grouped[club] = [name]
    return grouped
# print(group_by_club(players = [
#     {"name": "Salah", "club": "LFC"},
#     {"name": "Yamal", "club": "Barca"},
#     {"name": "Van Dijk", "club": "LFC"},
#     {"name": "Pedri", "club": "Barca"},
# ]))

def grp_by_status(tasks):
    grouped = {}

    for task in tasks:
        title = task["title"]
        status = task["status"]
        if status in grouped:
            grouped[status].append(title)
        else:
            grouped[status] = [title]
    return grouped

print(grp_by_status(tasks = [
    {"title": "Watch video", "status": "done"},
    {"title": "Solve 2 DSA", "status": "pending"},
    {"title": "Setup tracker", "status": "done"},
]))