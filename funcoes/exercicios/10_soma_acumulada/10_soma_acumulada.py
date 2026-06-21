def soma_acumulada(numero):
    if numero == 1:
        return 1

    return numero + soma_acumulada(numero - 1)


numero = int(input("Informe um número inteiro positivo: "))

resultado = soma_acumulada(numero)

print("***** Resultado *****\n")
print(f"A soma de 1 até {numero} é {resultado}.")