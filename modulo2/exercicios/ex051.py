print('PROGRESSÃO ARITIMÉTICA')
n = int(input('Informe o primeiro termo: '))
r = int(input('Informe a razão: '))
s = n
print('1. {} (1° termo)'.format(s))
for c in range(2,11):
    print('{}. {} + {} = {}({}° termo)'.format(c, s, r, s + r, c))
    s += r