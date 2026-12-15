print('ALISTAMENTO MILITAR')
anoatual = int(input('Informe em qual ano estamos: '))
anonasc = int(input('Iforme em qual ano você nasceu: '))
idade = anoatual - anonasc
if idade < 18:
    print('Você ainda vai se alistar.')
    ano = 18 - idade
    print('Você vai se alistar daqui {:.0f} anos'.format(ano))
elif idade == 18:
    print('Ja está na hora de você se alistar, o seu prazo é este ano.')
elif idade > 18:
    print('O seu prazo para se alistar ja acabou, você está atrasado.')
    ano = idade - 18
    print('Seu atraso é de {:.0f} anos.'.format(ano))