

l_alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',

    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]
u_alphabets = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',

    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

numbers = [
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
]

symbols = [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',

    '-', '_', '=', '+', '[', ']', '{', '}', '|', '\\',

    ':', ';', '"', "'", '<', '>', ',', '.', '?', '/',

    '~', '`'
]
# without inputs
for char in range(1, 5):
    random.choice(l_alphabets)
for char in range(1, 5):
    random.choice(u_alphabets)
for char in range(1, 5):
    random.choice(numbers)
for char in range(1, 5):
    random.choice(symbols)

# with inputs
lowers = int(input("how many lower case alphabets do you want: "))
uppers = int(input("how many upper case alphabets do you want: "))
nums = int(input("how many numbers do you want: "))
sym = int(input("how many symbols do you want: "))
password = ""
for char in range(0, lowers):
    l_rnd = random.choice(l_alphabets)
    password += l_rnd
for char in range(0, uppers):
    u_rnd = random.choice(u_alphabets)
    password += u_rnd
for char in range(0, nums):
    n_rnd = random.choice(numbers)
    password += n_rnd
for char in range(0, sym):
    s_rnd = random.choice(symbols)
    password += s_rnd
print(f"\nThe non-randomised one is: {password}")

pwdlist = []
randomised = ""
for i in password:
    pwdlist.append(i)
    a = random.choice(pwdlist)
    randomised += a
random.shuffle(pwdlist)
norep = ""
for i in pwdlist:
    norep += i
print(f"\nThe randomised one with repitition : {randomised}")
print(f"\nThe randomised one without repitition : {norep}\n")
