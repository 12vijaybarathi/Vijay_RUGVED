def cl(t):
    l = sum(c.isalpha() for c in t)
    w = len(t.split())
    s = t.count('.') + t.count('!') + t.count('?')
    if w == 0:
        return "Error"
    L = (l / w) * 100
    S = (s / w) * 100
    g = 0.0588 * L - 0.296 * S - 15.8
    return round(g)
