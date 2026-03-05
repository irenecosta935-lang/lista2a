def main():
    numero1 = int(input("Digite o primeiro numero: "))
    numero2 = int(input("Digite o segundo numero: "))

    if numero1 < numero2:
        print("Numero 1 é menor.")
    elif numero2 < numero1:
        print("Numero 2 é maior.")
    else:
        print("São iguais.")

main()