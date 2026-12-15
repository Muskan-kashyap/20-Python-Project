import string
import secrets

def gen():
    s1 = string.ascii_uppercase
    s2 = string.ascii_lowercase
    s3 = string.digits
    s4 = string.punctuation

    passlen = int(input("Enter the length of password: \n"))

    s = []
    s.extend(list(s1))
    s.extend(list(s2))
    s.extend(list(s3))
    s.extend(list(s4))

    
    password = ""
    for i in range(passlen):
        password += secrets.choice(s)

    print("Generated Password:", password)

gen()    