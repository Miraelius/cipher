import string
def ceaser_cipher(message,shift):
    s = string.ascii_uppercase
    alpha_index = {}
    sub = ""
    for i,c in enumerate(s):
      alpha_index[c] = i
    for w in message:
        if w in alpha_index:
            letter = alpha_index[w] + shift
            try :
                sub += s[letter]
            except IndexError:
                    letter = letter % 26
                    sub += s[letter]
        else: #if not capital letter, then add it without changing
                      sub += w
    return sub,shift
message = "ALI "
print(message)
enocded_message,shift = ceaser_cipher(message,8)
print(enocded_message)
decoded_message,_ = ceaser_cipher(enocded_message,shift*(-1))
print(decoded_message)


