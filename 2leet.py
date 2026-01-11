import numpy
l1 = numpy.array([2, 4, 3])
l2 = numpy.array([5, 6, 4])
sum = l1 + l2
def one(arr):
    carry = 0
    res = []
    for num in arr:
        tot = num + carry
        digit = tot % 10
        carry = tot // 10
        res.append(digit)


    if carry > 0:
        res.append(carry)
    return numpy.array(res)
print(one(sum))