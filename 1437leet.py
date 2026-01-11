k = [1,0,0,1,0,0,1]
n = 2
ones = []
for i in range(len(k)):
    if k[i] == 1:
        ones.append(i)
if len(ones) < 2:
    print(True)
else:
    for i in range(len(ones) - 1):
        firs_ind = ones[i]
        second_ind = ones[i + 1]
        dis = (second_ind - firs_ind) - 1
        if dis < n:
            print(False)
            break
    else:
        print(True)