from math import *

from IPython.utils.PyColorize import pride_theme

with open('run.txt', 'r', encoding='utf-8') as file:
    s = file.readlines()
k = ['']*len(s)
with open('plan.txt', 'w', encoding='utf-8') as file:
    for i in s:
        a = i.rstrip().split()
        for j in range(len(a)):
            if a[j].isdigit():
                d = f'{a[j]}. {' '.join(a[:j] + a[j+1:])}'
                k[int(a[j]) - 1] = d
                break
    print(*k, sep='\n',  file=file)





#
# with open('poem.txt', 'r', encoding='utf8') as f:
#     s = [i.rstrip('\n') for i in f.readlines()]
# with open('counting.txt', 'w', encoding='utf8') as f:
#     for i in range(len(s)):
#         print(i + 1, '-', s[i], file=f)

# a = input()
# with open('function.txt', 'w', encoding='utf-8') as f:
#     for i in range(201):
#         x = i/100
#         print(x, round(eval(a), 3), sep='\t', file=f)

# n = int(input())
# d = 0
# s = []
# for i in range(n):
#     a = input()
#     if len(a) > d:
#         d = len(a)
#     s.append(a)
#
# with open('giraffe_equation.txt', 'w', encoding='utf-8') as f:
#     w = ''.join(s)
#     for i in range(0, len(w), d):
#         print(w[i:i + d], file=f)

# n = int(input())
# with open('wises.txt', 'r', encoding='utf-8') as f:
#     i = f.readlines()
# if n > len(i):
#     print('Мудрости закончились.')
# else:
#     print(i[n - 1].rstrip())


# import collections
#
# s = collections.defaultdict(int)
# f = open('revision.txt', 'r').read().rsplit()[0]
# for i in f:
#     s[i] +=1
#     print(s[i], end=' ')
