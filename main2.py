from decimal import Decimal, getcontext

getcontext().prec = 10
# Pede do usuário o número de triângulos.
pedido = int(input("Insira o número de triângulos: "))
# Insira as coordenadas de cada triângulo.
triangulos = []
for i in range(pedido):
    pedido2 = input("Insira a coordenada do triangulo (ex.: '(1,2) (3,4) (2,2)': ").split(' ')
    triangulo_questao = [(int(x[1]), int(x[3])) for x in pedido2]
    det_a = (triangulo_questao[0][0] * triangulo_questao[1][1] * 1) + (triangulo_questao[0][1] * 1 * triangulo_questao[2][0]) + (1 * triangulo_questao[1][0] * triangulo_questao[2][1]) - ((1 * triangulo_questao[1][1] * triangulo_questao[2][0]) + (triangulo_questao[0][0] * 1 * triangulo_questao[2][1]) + (triangulo_questao[0][1] * triangulo_questao[1][0] * 1))
    area_triangulo = float(abs(det_a) / 2)
    print(f"Det(A) = {det_a}")
    print(f"Área do triângulo =  {area_triangulo}")
    triangulos.append(area_triangulo)
# Mostra os triângulos e informa a área total (somatória das áreas dos triângulos).
print(sum(triangulos))
