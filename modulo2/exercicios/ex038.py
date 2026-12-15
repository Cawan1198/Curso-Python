num1 = int(input('Informe o primeiro valor: '))
num2 = int(input('Informe o segundo valor: '))
if num1 > num2:
    print('O \033[0;33mprimeiro valor\033[m é \033[0;34mmaior\033[m!')
elif num2 > num1:
    print('O \033[0;33msegundo valor\033[m é \033[0;34mmaior\033[m!')
elif num1 == num2:
    print('\033[0;33mNão existe\033[m valor maior, os dois são \033[0;34miguais\033[m!')