import random

keyboard = "`~!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM1234567890"

user_response = input("Por favor ingrese la longitud de su contraseña deseada: ")

while not user_response.isdigit() or int(user_response) <= 3:
    print("Entrada inválida. Por favor ingrese un número entero positivo mayor que 3.\n")
    user_response = input("Por favor ingrese la longitud de su contraseña deseada: ")

password_length = int(user_response)

password = ""
for i in range(password_length):
    password += random.choice(keyboard)
    
print("Su contraseña generada es:", password)

