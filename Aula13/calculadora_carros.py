valor_pago = float(input('Digite o valor pago: '))
valor_investido = float(input('Valor investido: '))
valor_venda = float(input('Valor da venda: '))

custo_total = valor_pago + valor_investido
lucro = valor_venda - custo_total

print('Custo total: R$ ' + str(custo_total))
print('Lucro obtido: R$ ' + str(lucro))

if lucro > 0:
    print('Barganha')
elif lucro < 0:
    print('Prejuizo')
else:
    print('Empate')