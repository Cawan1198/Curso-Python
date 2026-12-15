l1 = float(input('Digite o primeiro lado: '))
l2 = float(input('Digite o segundo lado: '))
l3 = float(input('Digite o terceiro lado: '))
if l1 < l2 + l3 and l2 < l1 + l3 and l3< l1 + l2:
    print('Pode formar um triângilo? Sim.')
    if l1 == l2 and l1 == l3:
        print('O triângulo é EQUILÁTERO(todos os lados iguais)')
    elif l1 == l2 or l1 == l3 or l2 == l3:
        print('O triângulo é ISÓSCELES(dois lados iguais)')
    else:
        print('O triângulo é ESCALENO(todos os lados diferentes)')
else:
    print('Pode formar um triângilo? Não.')