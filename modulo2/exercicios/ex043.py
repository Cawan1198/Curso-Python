print('CÁLCULO IMC')
peso = float(input('Qual o seu peso? '))
altura = float(input('Qual a sua altura? '))
imc = peso / (altura**2)
print('O seu IMC é {:.1f}.'.format(imc))
if imc >= 18.5 and imc < 25:
    print('\033[0;32mPESO IDEAL\033[m')
elif imc >= 25 and imc < 30:
    print('\033[0;33mSOBRE PESO\033[m')
elif imc >= 30 and imc <= 40:
    print('\033[0;31mOBESIDADE\033[m')
elif imc > 40:
    print('\033[0;31mOBESIDADE MÓRBIDA\033[m')
else:
    print('\033[0;31mABAIXO DO PESO\033[m')