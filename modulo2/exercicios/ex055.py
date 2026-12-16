maior = 0
menor = 0
for c in range(1, 6):
    peso = float(input('Iforme o {}° peso: '.format(c)))
    if c == 1:
        maior = peso
        menor = peso
    elif peso > maior:
        maior = peso
    elif peso < menor:
        menor = peso
print('O maior peso foi {:.1f}Kg e o menor foi {:.1f}Kg.'.format(maior, menor))