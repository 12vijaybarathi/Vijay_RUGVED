def divide_string(s, n):
    if len(s) % n != 0:
        print("Error: String length not divisible by n")
        return
    parts = [s[i:i+n] for i in range(0, len(s), n)]
    if all(p == parts[0] for p in parts):
        for p in parts:
            print(p)
    else:
        print("Error: Sequence not same")

string = input("Enter the string: ")
n = int(input("Enter n: "))
divide_string(string, n)
