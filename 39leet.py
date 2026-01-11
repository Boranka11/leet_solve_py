cand= [2,3,6,7]
tar = 7
seen = []
def one(i, c_r, c_s):
    if c_s == tar:
        seen.append(list(c_s))
    if c_r > tar or i >= len(cand):
        return
    c_r.append(cand[i])
    one(i+1, c_r, c_s)
one(0,[],0)
print(seen)
