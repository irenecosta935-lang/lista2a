def main():
    numero1 = int(input("Digite o primeiro numero: "))
    numero2 = int(input("Digite o segundo numero: "))
    numero3 = int(input("Digite o terceiro numero: "))

    if numero1 < numero2:
        print("Numero 1 é menor.")
    elif numero2 < numero1:
        print("Numero 2 é maior.")
    elif numero3 < numero1 and numero2:
        print("O numero 3 é maior. ")
    else:
        print("São iguais.")

main()