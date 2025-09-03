# Crie um pseudocodigo que calcule a nota minima necessaria na P2 para voce passar na disciplina (considere a regra usada no curso e que voce nao fara substutivo) voce devere pedir para o usuario entrar com as outras notas.


import os 

while True:
    
    os.system('cls')

    def calculo(): 
        resul = 18 - (notap1 + notaat)
        print (f'voce prescisa tirar {resul} na P2')

    print ('🅲🅰🅻🅲🆄🅻🅾 🅳🅰 🅼🅴🅳🅸🅰')

    notap1 = float(input('Digite a sua primeira nota: '))
    notaat = float(input('Digite a sua terceira nota: '))

    media = (0.3 * notap1 ) + (0.4 * notaat)
    print (f'A sua media: {media:.2}')

    if media >= 6:
        print ('Aprovado! Sua nota na P2 sera apenas para complementar')
    elif media < 4:
        print ('REPROVADO OTARIOO')
    elif media >= 4 and media < 6:
        calculo ()
    else: 
        print ()
    
    repetir = input ('Deseja repetir as operações? (s/n): ')
    if repetir.lower () == 's': 
        print ()
    else: 
        print ('Saindo, obrigado pela preferencia!')
        break 