preco = float(input('Preço das compras: R$'))
print('''FORMAS DE PAGAMENTO
[ 1 ] à vista dinheiro/PIX
[ 2 ] à vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão''')
opcao = str(input('Qual é a opção? '))

if opcao == '1':
    print('Total R${:.2f}'.format(preco - preco * 10 / 100))
elif opcao == '2':
    print('Total R${:.2f}'.format(preco - preco * 5 / 100))
elif opcao == '3':
    print('Sua compra será parcelada em 2x de R${:.2f} SEM JUROS.'.format(preco / 2))
elif opcao == '4':
    totparc = int(input('Quantas parcelas? '))
    if totparc >=3:
        total = preco + preco * 20 / 100
        print('Sua compra será parcelada em {:.0f}x de R${:.2f} COM JUROS.'.format(totparc, total / totparc))
    else:
        print('Para essa opção, o mínimo são 3 parcelas!')    
else:
    print('OPÇÃO INVÁLIDA de pagamento. Tente novamente!')