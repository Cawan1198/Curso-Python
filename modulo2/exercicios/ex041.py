print('CONFEDERAÇÃO NACIONAL DE NATAÇÃO')
anoatual = int(input('Informe em que ano estamos: '))
anonasc = int(input('Iforme em que ano você nasceu: '))
idade = anoatual - anonasc
if idade >= 10 and idade <= 14:
    print('Você tem {:.0f} anos e está na categoria de nadador: INFANTIL'.format(idade))
elif idade >= 15 and idade <= 19:
    print('Você tem {:.0f} anos e está na categoria de nadador: JUNIOR'.format(idade))
elif idade == 20:
    print('Você tem {:.0f} anos e está na categoria de nadador: SÊNIOR'.format(idade))
elif idade > 20:
    print('Você tem {:.0f} anos e está na categoria de nadador: MASTER'.format(idade))
else:
    print('Você tem {:.0f} anos e está na categoria de nadador: MIRIM'.format(idade))