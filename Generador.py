import random

chars = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

rin = int(input("Dime de qué longitud necesitas la contraseña: "))

password = ""

for i in range(rin):
    password += random.choice(chars)

print("Tu contraseña es:", password)
