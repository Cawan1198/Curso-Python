print('PROGRESSÃO ARITIMÉTICA')
n = int(input('Informe o primeiro termo: '))
r = int(input('Informe a razão: '))
termo = n
c = 1
total = 0
cont = 10
while cont != 0:    
    total += cont
    while c <= total:
        print('{} -> '.format(termo), end= '')
        termo += r
        c += 1
    print('PAUSA')
    cont = int(input('Quantos termos você quer mostrar a mais? '))
print('Progressão finalizada com {} termos mostrados.'.format(total))
    