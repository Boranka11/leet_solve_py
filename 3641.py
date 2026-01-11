n = [1,2,3,9]
add = list()
for i in range (len(n)):
    if i == len(n) - 1:
        n[i] += 1
    elif i == len(n) -1:
        if n[i] > 9:
            n[i] += 1

    print(n)
