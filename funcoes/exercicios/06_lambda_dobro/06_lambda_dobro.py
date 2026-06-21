def calcular_dobro(numero): 
  resultado = numero * 2
  return resultado

numero = int(input('Informe o número a ser calculado: '))

print('****** Resultado ******')
print(f'\nO dobro de {numero} é: {calcular_dobro(numero)}')