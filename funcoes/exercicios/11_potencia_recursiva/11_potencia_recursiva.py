def calcular_potencia(base, expoente):
  if expoente == 0 :
    return 1
  
  return base * calcular_potencia(base, expoente - 1)

base = int(input('Informe a base:'))

expoente = int(input('Informe o expoente: '))

resultado = calcular_potencia(base, expoente)

print("***** Resultado *****\n")
print(f"{base} elevado a {expoente} = {resultado}")