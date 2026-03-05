def main():
    num1 = int(input("Digite o 1º número: "))
    num2 = int(input("Digite o 2º número: "))
    num3 = int(input("Digite o 3º número: "))

    menor = obter_menor(num1, num2, num3)
    maior = obter_maior(num1, num2, num3)

    print(f"Ordem crescente: {menor} {maior}")


def obter_menor(num1, num2, num3):
    if num1 <= num2 and num1 <= num3:
        return num1
    elif num2 <= num1 and num2 <= num3:
        return num2
    else:
        return num3


def obter_maior(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3
    

main()
