def check_card(num):
    num = num.replace(" ", "")
    if not num.isdigit():
        return False
    total = 0
    rev = num[::-1]
    for i in range(len(rev)):
        d = int(rev[i])
        if i % 2 == 1:
            d = d * 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0