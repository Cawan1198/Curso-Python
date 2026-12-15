valor_casa = float(input('Valor da casa: R$'))
salario = float(input('Salário do comprador: R$'))
anos = int(input('Quantos anos de financiamento? '))

prestacao = valor_casa / (anos * 12)
minimo = salario * 30 / 100

print(f'Para pagar uma casa de R${valor_casa:.2f} em {anos} anos, a prestação será de R${prestacao:.2f}')

if prestacao <= minimo:
    print('Empréstimo pode ser CONCEDIDO!')
elif prestacao > minimo
    print('Empréstimo NEGADO!')
else:
    if salario < 1000:
    print('Salário muito baixo.')