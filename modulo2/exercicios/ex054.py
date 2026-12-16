anoatual = 2026
menor = 0
maior = 0
for c in range(1, 8):
    ano = int(input('Iforme o ano de nascimento da {}° pessoa: '.format(c)))
    if anoatual - ano >= 21:
        maior = maior + 1
    else:
        menor = menor + 1
print('{} pessoas já atingiram a maioridade.'.format(maior))
print('{} pessoas ainda não atingiram a maioridade.'.format(menor))