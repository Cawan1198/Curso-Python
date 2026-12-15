ano_atual = 2026
nascimento = int(input('Ano de nascimento: '))
sexo = str(input('Sexo [M/F]: ')).strip().upper()
idade = ano_atual - nascimento

print(f'Quem nasceu em {nascimento} tem {idade} anos em {ano_atual}.')

if sexo == 'F':
    print('Você não precisa fazer alistamento obrigatório.')
elif idade == 18:
    print('Você tem que se alistar IMEDIATAMENTE!')
elif idade < 18:
    saldo = 18 - idade
    print(f'Ainda faltam {saldo} anos para o alistamento.')
elif idade > 18:
    saldo = idade - 18
    print(f'Você já deveria ter se alistado há {saldo} anos.')
    if saldo > 10:
        print('Atenção: Seu atraso é superior a 10 anos!')
    elif saldo > 5:
        print('Atenção: Seu atraso é superior a 5 anos!')