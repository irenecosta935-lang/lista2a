def main():
    numero1 = int(input("Digite o numero 1"))
    numero2 = int(input("Digite o numero 2"))
    numero3= int(input("Digite o numero 3"))


    if numero1 == numero2  and numero2 == numero3:
     print("Os tres numeros sao iguais")
    elif numero1 == numero2:
       print("Dois dos numeros sao iguais")
    else:
       print("Nenhum é igual")

main()