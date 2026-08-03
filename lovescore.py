

def calculate_love_score(name1, name2):
    t = 0
    r = 0
    u = 0
    e = 0
    l = 0
    o = 0
    v = 0

    names = (name1 + name2).lower()
    for i in names:
        if i == "t":
            t += 1
        elif i == "r":
            r += 1
        elif i == "u":
            u += 1
        elif i == "e":
            e += 1
        elif i == "l":
            l += 1
        elif i == "o":
            o += 1
        elif i == "v":
            v += 1
    print(f"T occurs {t} times")
    print(f"R occurs {r} times")
    print(f"U occurs {u} times")
    print(f"E occurs {e} times")
    t1 = t + r + u + e
    print(f"Total = {t1}")
    print(f"L occurs {l} times")
    print(f"O occurs {o} times")
    print(f"V occurs {v} times")
    print(f"E occurs {e} times")
    t2 = l + o + v + e
    print(f"Total = {t2}")

    ls = str(t1) + str(t2)
    print(f"\nLove Score = {ls}")


calculate_love_score("yuvraj", "ahuja")
