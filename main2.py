from decimal import Decimal, getcontext, InvalidOperation

getcontext().prec = 10
# Pede do usuário o número de triângulos.
while True:
    try:
        pedido = int(input("Insira o número de triângulos: "))
        if pedido <= 0:
            print("Número de triângulos inválido. Tente novamente.")
            continue
        break
    except ValueError:
        print("Valor desconhecido. Tente novamente.")
        continue
# Insira as coordenadas de cada triângulo.
triangulos = []
contador = 0
while contador < pedido:
    try:
        pedido2 = input("Insira a coordenada do triangulo (ex.: '(1,2) (3,4) (2,2)': ").split()
        res = [[Decimal(x) for x in j.strip('()').split(',')] for j in pedido2]
        if not all(y.is_finite() for x in res for y in x):
            print("Valor NaN/Infinito encontrado. Tente novamente.")
            continue
        if len(res) != 3:
            print("Usuário passou mais ou menos de 3 coordenadas. Tente novamente.")
            continue
    except InvalidOperation:
        print("Caracteres desconhecidos. Tente novamente.")
        continue
    if any(len(x) != 2 for x in res):
        print("Usuário passou uma coordenada só ou coordenadas (x, y, z). Tente novamente.")
        continue
    (x1, y1), (x2, y2), (x3, y3) = res
    det_a = (x1 * y2 * 1) + (y1 * 1 * x3) + (1 * x2 * y3) - ((1 * y2 * x3) + (x1 * 1 * y3) + (y1 * x2 * 1))
    area_triangulo = abs(det_a) / 2
    print(f"Det(A) = {det_a}")
    print(f"Área do triângulo =  {area_triangulo}")
    triangulos.append(area_triangulo)
    contador += 1
# Mostra os triângulos e informa a área total (somatória das áreas dos triângulos).
print(f"Número de triângulos = {pedido} ")
print(f"A soma de todas as áreas dos triângulos = {sum(triangulos)}")

# (-2,-1) (3,-1) (0,4)
