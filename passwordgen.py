import random
import string
pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

# password = ""
# for i in range(pass_len):
#     password += random.choice(charValues)
# print("yor random password is:",password)

# res = [random.choice(charValues) for i in range(pass_len)]   #for list
# print(res)

password = "".join([random.choice(charValues) for i in range(pass_len)])
print(password)

