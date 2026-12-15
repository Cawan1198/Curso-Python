ano_atual = 2026
nascimento = int(input('Ano de nascimento do atleta: '))
idade = ano_atual - nascimento

print(f'O atleta tem {idade} anos.')

if idade <= 9:
    print('Classificação: MIRIM')
elif idade <= 14:
    print('Classificação: INFANTIL')
elif idade <= 19:
    print('Classificação: JÚNIOR')
elif idade <= 25:
    print('Classificação: SÊNIOR')
else idade > 25:
    print('Classificação: MASTER')
    if idade > 60:
        print('Observação: Necessário atestado cardiológico.')