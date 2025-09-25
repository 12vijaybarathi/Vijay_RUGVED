def hill(n):
    s = str(n)
    i = 1
    while i<len(s) and s[i]>s[i-1]:
        i += 1
    a = i - 1 #peak index ig(hopefully)
    if i == 1 or i == len(s):
        return False
    while i<len(s) and s[i-1]>s[i]:
        i += 1
    if i == len(s):
        return True