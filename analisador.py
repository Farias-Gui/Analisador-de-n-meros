R = 'S'
C = S = M = MA = ME = P = I = Z = PO = NE = 0
while R == 'S':
    try:
        N = int(input('Digite um numero '))
    except:
        print('Dados invalidos, tente novamente')
        continue
    R = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    S += N
    C += 1
    if C == 1:
        MA = N
        ME = N
    else:
        if N > MA:
            MA = N
        if N < ME:
            ME = N
    if N == 0:
        Z += 1
    elif N % 2 == 0:
        P += 1
    else:
        I += 1
    if N > 0:
        PO += 1
    elif N < 0:
        NE += 1
if C > 0:
    M = S / C
else:
    M = 0
print('O total de numeros digitados é: {}'.format(C))
print('A soma dos numeros digitados é: {}'.format(S))
print('A media dos numeros digitados é: {:.2f}'.format(M))
print('O maior numero digitado é: {}'.format(MA))
print('O menor numero digitado é: {} '.format(ME))
print('O total de numeros pares é: {}'.format(P))
print('O total de numeros impares é: {}'.format(I))
print('O total de numero positivos é: {}'.format(PO))
print('O total de numeros negativos é: {}'.format(NE))
print('O total de numeros nulos digitados é: {}'.format(Z))
