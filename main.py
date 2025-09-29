import random
simbol = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
notpassword = ""
dlina = int(input("введите длинну пароля!"))
for i in range(dlina):
    notpassword += random.choice(simbol)
print(notpassword)