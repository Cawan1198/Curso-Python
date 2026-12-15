from time import sleep
print('\033[0;31m-=\033[m' * 11)
print('\033[1;33mFINANCIAMENTO DE IMÓVEL\033[m')
print('\033[0;31m-=\033[m' * 11)
vcasa = float(input('Qual o valor do imóvel? R$'))
sal = float(input('Qual o seu salário? R$'))
pcsal = sal * 30 / 100
parcela = int(input('Você pode fazer uma simulaçao parcelando R${:.0f} em até 120x, informe o total de parcelas: '.format(vcasa)))
totparcela = vcasa / parcela
continuar = str(input('Você escolheu {:.0f} parcelas e o valor de cada parcela é R${:.2f}\nDigite S para continuar N ou cancelar: [S/N] '.format(parcela, totparcela)))
if continuar == 'S':
    print('Ok, vamos contiuar!')
    print('\033[0;32mPROCESSANDO...\033[m')
    sleep(3)
else:
    print('Ok, obrigado!')
if totparcela < pcsal:
    print('\033[0;32mO FINANCIAMENTO FOI APROVADO!\033[m')
    print('O seu empréstimo é de R${:.0f} em {:.0f}x de R${:.2f}.'.format(vcasa, parcela, totparcela))
else:
    print('\033[0,31mInfelizmente o seu financiamento foi reprovado!')
