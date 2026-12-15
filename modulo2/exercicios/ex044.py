print('-' * 9)
print('PAGAMENTO')
print('-' * 9)
valor = float(input('Qual o valor do produto? R$'))
print('-' * 18)
print('''FORMA DE PAGAMENTO
[ 1 ] - À VISTA(DINHEIRO) = 10% DESCONTO
[ 2 ] - À VISTA(CARTÃO) = 5% DESCONTO
[ 3 ] - 2X(CRÉDITO) = 0% DESCONTO
[ 4 ] - 3X OU +(CRÉDITO) = 20% JUROS''')
print('-' * 18)
forma = str(input('Escolha uma das opções acima: '))
if forma == '1':
    print('Você digitou 1 e ganhou 10% de desconto, o novo valor é R${:.2f}'.format(valor - valor * 10 / 100))
elif forma == '2':
    print('Você digitou 2 e ganhou 5% de desconto, o novo valor é R${:.2f}'.format(valor - valor * 5 / 100))
elif forma == '3':
    print('Você digitou 3, você deve pagar 2x de R${:.2f}'.format(valor / 2))
elif forma == '4':
    novvalor = valor * 20 / 100 + valor
    parc = int(input('Você digitou 4, escolha a quantidade de parcelas: '))
    print('Você escolheu {:.0f} parcelas no valor de R${:.2f}, o total ficou R${:.2f}'.format(parc, novvalor / parc, novvalor))
else:
    print('\033[0;31mOpção inválida de pagamento. Tente novamente!\033[m')