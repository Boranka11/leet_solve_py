

def parentheses(l_c: int, r_c: int, c_str: str):
    n = 3
    if l_c > n or r_c > n or l_c < r_c:
        return
    if l_c == n and r_c == n:
        result.append(c_str)
        return
    parentheses(l_c + 1, r_c ,c_str + '(')
    parentheses(l_c , r_c + 1, c_str + ')')
result = []
parentheses(0, 0, '')

print(result)
