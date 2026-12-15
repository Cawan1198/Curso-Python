not1 = float(input('Nota de português: '))
not2 = float(input('Nota de matemática: '))
not3 = float(input('Nota de geografia: '))
not4 = float(input('Nota de inglês: '))
media = (not1 + not2 + not3 + not4) / 4
if media >= 7.0:
    print('\033[0;32mAPROVADO\033[m')
elif media >= 5.0 and media < 7.0:
    print('\033[0;33mRECUPERAÇÃO\033[m')
else:
    print('\033[0;31mREPROVADO\033[m')
print('A sua média foi: {:.1f}'.format(media))