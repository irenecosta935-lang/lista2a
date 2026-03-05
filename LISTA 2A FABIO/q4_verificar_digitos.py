def main():
  dezena = obter_dezena(numero)
  unidade =  obter_unidade(numero)
   
numero = int(input("Digite um número de 2 dígitos: "))

if dezena == unidade:
    print(f"Os algarismos são IGUAIS: dezena={dezena} e unidade={unidade}")
else:
    print(f"Os algarismos são DIFERENTES: dezena={dezena} e unidade={unidade}")

main()







