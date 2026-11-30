import string

def solve(s):
    upper = [n for n in s if n in string.ascii_uppercase]
    lower = [n for n in s if n in string.ascii_lowercase]
    if (len(upper) > len(lower)):
        return s.upper()
    elif ((len(lower) > len(upper))):
        return s.lower()
    else:
        return s.lower()

print(solve("code"))