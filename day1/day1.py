from math import prod

lst = []
count_lst = []
dic = {}
with open("data_day1.txt", "r") as file:
    for line in file:
        lst.append(int(line.strip("\n")))



dic = dict.fromkeys(lst)
for i in dic:
    dic.update({i:lst.count(i)})

print(dic)

dic = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True))

keys = list(dic)

top3_keys = keys[:3]
bottom3_keys = keys[-3:]

print(prod(top3_keys))
print(prod(bottom3_keys))