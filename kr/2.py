a = input().split()
a = list(set(a))
a.sort(key=lambda x: (-len(x), x))
for i in a:
    print(i)
