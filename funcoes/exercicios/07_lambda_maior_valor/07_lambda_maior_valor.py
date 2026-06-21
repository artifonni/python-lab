maior_valor = lambda a, b: a if a > b else b

investimento_a = float(input('Informe o investimento em Criptomoedas: '))
investimento_b = float(input('Informe o investimento em Dividendos: '))

print('******** Resultado ********\n')
print(f'O maior valor é R$ {maior_valor(investimento_a, investimento_b):.2f}')