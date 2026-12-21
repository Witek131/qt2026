import json

with open('nimals.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
data  = {x: data[x][1] - data[x][0] for x in data}
s = max(data.values())
for i in data:
    if data[i] == s:
        print(i)


import csv
#
# d = dict()
# while a := input():
#     s = a.split(': ')
#     d[s[0]] = [s[1]]
# while a := input():
#     s = a.split(': ')
#     d[s[0]] += [s[1]]
# while a := input():
#     s = a.split(': ')
#     d[s[0]] += [s[1]]
# with open('birds.csv', 'w', newline='') as csvfile:
#     s = csv.writer(csvfile, delimiter=';', quotechar='"')
#     s.writerow(['no', 'bird', 'song', 'time', 'place'])
#     d = sorted(d.items())
#     for i in range(len(d)):
#         s.writerow([i + 1] + [d[i][0]] + d[i][1])

with open('pets.csv', 'r', encoding='utf8') as f:
    reader = list(csv.DictReader(f, delimiter=',', quotechar='"'))
a = input()
print(*sorted(set([i[a] for i in reader])), sep = '\n')


#
# d = int(input())
# n = int(input())
# with open('holes.csv', 'w', encoding='utf8', newline='') as csvfile:
#     s = csv.writer(csvfile, delimiter=';')
#     s.writerow(['no', 'kilometer', 'stripe', 'area', 'depth', 'priority'])
#     for i in range(n):
#         a = [int(i) for i in input().split()]
#         if a[-1] * a[-2] > d:
#             k = 1
#         else:
#             k = 0
#         s.writerow([i+1]  + a + [k])


# with open("schedule.csv", encoding="utf-8") as f:
#     reader = csv.reader(f)
#     next(reader, None)
#     for row in reader:
#         print(row[1], int(row[2]) * 60 + int(row[3]), sep="\t")
