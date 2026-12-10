import string
def ceaser_cipher(message,shift):
    s = string.ascii_uppercase
    alpha_index = {}
    for i,c in enumerate(s):
      alpha_index[c] = i
    sub = ""
    for w in message:
       if w in alpha_index:
        letter = alpha_index[w] + shift
        try :
             sub += s[letter]
        except IndexError:
            letter = letter % 26
            sub += s[letter]
       else:
            sub += w
    return sub
print(ceaser_cipher("THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG!",-3   ))