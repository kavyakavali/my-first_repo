a = [10, 20, 30, 40, 50]
x = 30

l = 0
h = len(a) - 1

while l <= h:
    m = (l + h) // 2

    if a[m] == x:
        print("Found")
        break
    elif x > a[m]:
        l = m + 1
    else:
        h = m - 1
else:
    print("Not Found")