import random
allsigns = ("+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890")
length = int(input("jak długie ma być hasło: 7"))
generated_password = ''
for i in range(length):
    generated_password = generated_password + random.choice(allsigns)
print(generated_password)
