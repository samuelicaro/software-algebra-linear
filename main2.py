from decimal import Decimal, getcontext

getcontext().prec = 10
# Pede do usuário o número de triângulos.
pedido = int(input("Insira o número de triângulos: "))
# Insira as coordenadas de cada triângulo.
triangulos = []
for i in range(pedido):
    pedido2 = input("Insira a coordenada do triangulo (ex.: '(1,2) (3,4) (2,2)': ").split(' ')
    soma_virgula = [[x for x in y if x == ','] for y in pedido2]
    if len(soma_virgula[0]) == 2:
        triangulo_questao = [(int(x[1]), int(x[3]), int(x[5])) for x in pedido2]
        det_a = (triangulo_questao[0][0] * triangulo_questao[1][1] * triangulo_questao[2][2]) + (triangulo_questao[0][1] * triangulo_questao[1][2] * triangulo_questao[2][0]) + (triangulo_questao[0][2] * triangulo_questao[1][0] * triangulo_questao[2][1]) - ((triangulo_questao[0][2] * triangulo_questao[1][1] * triangulo_questao[2][0]) + (triangulo_questao[0][0] * triangulo_questao[1][2] * triangulo_questao[2][1]) + (triangulo_questao[0][1] * triangulo_questao[1][0] * triangulo_questao[2][2]))
        print(Decimal(det_a) / Decimal(2))
        print(f"Área do triângulo: {float(abs(det_a) / 2)}")
    # triangulo_questao = [(int(x[1]), int(x[3])) for x in pedido2]
    # print(triangulo_questao)
    # matriz_triangulos = [[triangulo_questao[0][0], triangulo_questao[0][1], 1], [triangulo_questao[1][0], triangulo_questao[1][1], 1], [triangulo_questao[2][0], triangulo_questao[2][1], 1]]
    # triangulos.append(matriz_triangulos)
# Mostra os triângulos e informa a área total (somatória das áreas dos triângulos).
# [2 3 1]
# [4 2 1]
# [3 4 1]
