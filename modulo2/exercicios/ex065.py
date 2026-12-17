continuar = 0
quantidade = 0
soma = 0
maior = 0
menor = 0
media = 0
while continuar != 'N':
    num = int(input('Digite um número: '))
    soma += num
    quantidade += 1
    if quantidade == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
media = soma / quantidade
print('Você digitou {} números e a média foi {:.2f}'.format(quantidade, media))
print('O maior valor foi {} e o menor foi {}.'.format(maior, menor))