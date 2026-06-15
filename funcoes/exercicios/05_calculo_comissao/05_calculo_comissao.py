def calcular_comissao(valor_vendido, percentual_comissao):
    comissao_calculada = valor_vendido * (percentual_comissao / 100)
    return comissao_calculada


print('*********** Calcular Comissão ***********\n')

valor_vendido = float(input('Informe o valor vendido: '))
percentual_comissao = float(input('Informe o percentual de comissão: '))

print(f'\nValor vendido: R$ {valor_vendido:.2f}')

valor_comissao = calcular_comissao(valor_vendido, percentual_comissao)

print(f'Valor da comissão: R$ {valor_comissao:.2f}')