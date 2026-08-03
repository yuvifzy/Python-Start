l_alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',

    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]


# def encrypt(ot, sft):
#     encrypted_text = ""
#     for i in ot:
#         idx = l_alphabets.index(i)
#         new_idx = (idx + sft) % len(l_alphabets)
#         i = l_alphabets[new_idx]

#         encrypted_text += i
#     print(encrypted_text)


# def decrypt(et, sft):
#     decrypted_text = ""
#     for i in et:
#         idx = l_alphabets.index(i)
#         new_idx = (idx - sft) % len(l_alphabets)
#         i = l_alphabets[new_idx]

#         decrypted_text += i
#     print(decrypted_text)

def crypt(txt, sft, direction):
    if direction == "decode":
        sft *= -1
    ciphered = ""
    for i in txt:
        if i.isalpha():
            idx = l_alphabets.index(i)
            new_idx = (idx + sft) % len(l_alphabets)
            i = l_alphabets[new_idx]
        else:
            i = i

        ciphered += i
    print(f"Your caeser cipher {direction}d text is {ciphered}")


c = True
while c == True:
    option = input(
        "Choose whether you want to encode or decode, or type q to quit: ").lower()

    # if option == "encode":
    #     text = input("Please enter the text you want to encode: ").lower()
    #     shift = int(input("Enter the shift value: "))

    #     encrypt(text, shift)

    # elif option == "decode":
    #     text = input("Please enter the text you want to decode: ").lower()
    #     shift = int(input("Enter the shift value: "))

    #     decrypt(text, shift)
    if option == "encode" or "decode":
        text = input(f"Please enter the text you want to {option}: ").lower()
        shift = int(input("Enter the shift value: "))

        crypt(text, shift, option)

    elif option == "q":
        print("Goodbye, enjoy your caeser salad.")

    else:
        print("please choose a valid option")
        c = False
