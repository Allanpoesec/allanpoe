import random
import string

def generar_password(longitud=12):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(caracteres) for _ in range(longitud))
    return password

if __name__ == "__main__":
    try:
        longitud = int(input("Longitud de la contraseña (valor por defecto 12): ") or 12)
        print("Contraseña generada:", generar_password(longitud))
    except ValueError:
        print("Por favor, introduce un número válido.")
