def contagem_regreciva(numero) :
  if numero == 0 :
    print('Lançamento realizado!')
    return
  
  print(numero)
  contagem_regreciva(numero - 1)

contagem_regreciva(10)