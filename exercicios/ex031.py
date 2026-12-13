kmviagem = int(input('Qual a distância da viagem em KM? '))
if kmviagem <= 200:
    valorkm = kmviagem * 0.50
    print('Cobramos R$0.50 por KM quando a distância é menor que 200KM, o valor da sua passagem é R${:.2f}'.format(valorkm))
else:
    valorkm = kmviagem * 0.45
    print('Cobramos R$0.45 por KM quando a distância é maior que 200KM, o valor da sua passagem é R${:.2f}'.format(valorkm))