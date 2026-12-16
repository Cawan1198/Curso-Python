s = 0
hmais = 0
idademaior = 0
mulher20mais = 0
for c in range(1, 5):
    nome = str(input('Qual o seu nome? '))
    sexo = str(input('Qual o seu sexo? [F/M] ')).strip().upper()
    idade = int(input('Qual a sua idade? '))
    s += idade
    if sexo == 'M' and idade > idademaior:
        idademaior = idade
        hmais = nome
    if sexo == 'F' and idade > 20:
        mulher20mais += 1
media = s / 4
print('A média de idade do grupo é {:.0f} anos'.format(media))
print('O homem mais velho se chama {}.'.format(hmais))
print('{} mulheres tem mais de 20 anos.'.format(mulher20mais))