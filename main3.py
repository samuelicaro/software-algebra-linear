# Software de Cálculo Numérico - Regressão Linear Simples, Quadrática e Exponencial
# Fórmulas conforme a aula de Determinantes e SEL (numeração do rodapé dos slides):
#   - determinante 2x2 (slide 3) e Regra de Sarrus 3x3 (slide 4);
#   - Regra de Cramer: x_j = det_j / det(A) (slide 16);
#   - Regressão Linear Simples: sistema do slide 22;
#   - Regressão Exponencial: sistema com ln(y) e a = e^A (slide 25);
#   - Regressão Quadrática: sistema 3x3 (slide 29) com as linhas divididas (slide 30).

from decimal import Decimal, getcontext, InvalidOperation
import tkinter as tk
from tkinter import messagebox

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# casas significativas das operações com decimal
getcontext().prec = 28

MODELOS = {
    1: "Linear Simples",
    2: "Regressão Quadrática",
    3: "Regressão Exponencial",
}


# transforma um ponto em texto
def ler_ponto(texto):
    try:
        coordenadas = [Decimal(c) for c in texto.strip("()").split(",")]
    except InvalidOperation:
        raise ValueError(f"Ponto inválido: '{texto}'. Use o formato (x,y), sem espaços.") from None
    if len(coordenadas) != 2:
        raise ValueError(f"Ponto inválido: '{texto}'. Use apenas duas coordenadas (x,y).")
    if not all(c.is_finite() for c in coordenadas):
        raise ValueError(f"Ponto inválido: '{texto}'. NaN e infinito não são aceitos.")
    return tuple(coordenadas)
# regras de entrada de dados
def ler_pontos(texto, n):
    pedacos = texto.split()
    if len(pedacos) != n:
        raise ValueError(f"Informe exatamente {n} pontos, ex.: (1,2) (3,4) (2,2).")
    return [ler_ponto(p) for p in pedacos]

# somatórios
def soma_x(xs, k):
    total = Decimal(0)
    for x in xs:
        if k == 0:
            total += 1
        else:
            total += x ** k
    return total

# soma de (x^k . y)
def soma_xy(xs, ys, k):
    total = Decimal(0)
    for i in range(len(xs)):
        if k == 0:
            total += ys[i]
        else:
            total += (xs[i] ** k) * ys[i]
    return total

# determinantes
# 2x2: produto da diagonal principal menos o da diagonal secundaria
def det_2x2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


# 3x3: regra de sarrus
def det_3x3(m):
    return (m[0][0] * m[1][1] * m[2][2] + m[0][1] * m[1][2] * m[2][0] + m[0][2] * m[1][0] * m[2][1]
            - (m[0][2] * m[1][1] * m[2][0] + m[0][0] * m[1][2] * m[2][1] + m[0][1] * m[1][0] * m[2][2]))


def determinante(m):
    if len(m) == 2:
        return det_2x2(m)
    return det_3x3(m)


# regra de cramer : x_j = det_j / det(A)
def cramer(A, B):
    n = len(B)
    det_A = determinante(A)
    if abs(det_A) < Decimal("1e-20"):
        raise ValueError("Não foi possível ajustar o modelo (det(A) = 0). "
                         "Verifique se há pontos suficientes e com valores de x diferentes.")

    solucao = []
    for j in range(n):
        # copia A e troca a coluna j por B
        Aj = []
        for i in range(n):
            linha = list(A[i])
            linha[j] = B[i]
            Aj.append(linha)
        solucao.append(determinante(Aj) / det_A)
    return solucao


# regressões
# Regressão Linear Simples:
# na + (Σx)b = Σy
# (Σx)a + (Σx²)b = Σxy
def regressao_linear(xs, ys):
    n = len(xs)
    A = [[Decimal(n), soma_x(xs, 1)],
         [soma_x(xs, 1), soma_x(xs, 2)]]
    B = [soma_xy(xs, ys, 0), soma_xy(xs, ys, 1)]
    return cramer(A, B)


# Regressão Quadrática: sistema 3x3 com Σx, Σx², Σx³ e Σx⁴
def regressao_quadratica(xs, ys):
    n = len(xs)
    A = [[Decimal(n), soma_x(xs, 1), soma_x(xs, 2)],
         [soma_x(xs, 1), soma_x(xs, 2), soma_x(xs, 3)],
         [soma_x(xs, 2), soma_x(xs, 3), soma_x(xs, 4)]]
    B = [soma_xy(xs, ys, 0), soma_xy(xs, ys, 1), soma_xy(xs, ys, 2)]

    # divide a 1ª linha por Σx², a 2ª por Σx³
    # e a 3ª por Σx⁴ (só divide se esse valor nao for zero)
    for i in range(3):
        divisor = A[i][2]
        if divisor != 0:
            for j in range(3):
                A[i][j] = A[i][j] / divisor
            B[i] = B[i] / divisor

    return cramer(A, B)


# Regressão Exponencial: y = a.e^(bx)
# nA + (Σx)b = Σln(y)
# (Σx)A + (Σx²)b = Σ(x.ln(y))  e  a = e^A
def regressao_exponencial(xs, ys):
    for y in ys:
        if y <= 0:
            raise ValueError("A regressão exponencial exige todos os valores de y maiores que zero.")
    ln_ys = [y.ln() for y in ys]
    A, b = regressao_linear(xs, ln_ys)
    return [A.exp(), b]


def calcular_coeficientes(opcao, xs, ys):
    if opcao == 1:
        return regressao_linear(xs, ys)
    if opcao == 2:
        return regressao_quadratica(xs, ys)
    return regressao_exponencial(xs, ys)


#valor do modelo em x
def valor_modelo(opcao, coef, x):
    if opcao == 1:
        return coef[0] + coef[1] * x
    if opcao == 2:
        return coef[0] + coef[1] * x + coef[2] * x * x
    return coef[0] * (coef[1] * x).exp()


#equação em texto
def fmt(numero):
    return f"{numero:.4f}"

def sinal(numero):
    return "-" if numero < 0 else "+"


def montar_equacao(opcao, coef, func, var):
    inicio = f"{func}({var}) = "
    if opcao == 1:
        return inicio + f"{fmt(coef[0])} {sinal(coef[1])} {fmt(abs(coef[1]))}{var}"
    if opcao == 2:
        return (inicio + f"{fmt(coef[0])} {sinal(coef[1])} {fmt(abs(coef[1]))}{var} "
                f"{sinal(coef[2])} {fmt(abs(coef[2]))}{var}²")
    return inicio + f"{fmt(coef[0])}·e^({fmt(coef[1])}{var})"


class App:
    def __init__(self, janela):
        self.janela = janela
        janela.title("Software de Regressão")
        janela.geometry("1050x720")

        self.xs = []
        self.ys = []
        self.func = "f"
        self.var = "x"
        self.opcao_usada = None
        self.coef = None
        self.curva = None
        self.ponto_modelo = None

        self.opcao = tk.IntVar(value=1)
        self.texto_equacao = tk.StringVar(value="Equação: -")
        self.texto_resultado = tk.StringVar(value="")

        self.montar_interface()
        self.desenhar()

    def montar_interface(self):
        tk.Label(self.janela, text="Bem vindo ao Software de Regressão!",
                 font=("Calibri", 20)).pack(pady=(8, 0))
        tk.Label(self.janela, text="Regressão Linear, Quadrática e Exponencial",
                 font=("Calibri", 18)).pack()
        corpo = tk.Frame(self.janela)
        corpo.pack(fill="both", expand=True, padx=10, pady=10)

        self.painel = tk.Frame(corpo)
        self.painel.pack(side="left", fill="y", padx=(0, 10))

        area_grafico = tk.Frame(corpo)
        area_grafico.pack(side="right", fill="both", expand=True)

        self.montar_painel()
        self.montar_grafico(area_grafico)

    def montar_painel(self):
        tk.Label(self.painel, text="Número de pontos:").pack(anchor="w")
        self.entrada_n = tk.Entry(self.painel, width=10)
        self.entrada_n.insert(0, "5")
        self.entrada_n.pack(anchor="w")

        tk.Label(self.painel, text="Nome da função (ex.: f):").pack(anchor="w", pady=(6, 0))
        self.entrada_func = tk.Entry(self.painel, width=10)
        self.entrada_func.insert(0, "f")
        self.entrada_func.pack(anchor="w")

        tk.Label(self.painel, text="Variável independente (ex.: x):").pack(anchor="w", pady=(6, 0))
        self.entrada_var = tk.Entry(self.painel, width=10)
        self.entrada_var.insert(0, "x")
        self.entrada_var.pack(anchor="w")

        tk.Label(self.painel, text="Pares (x,y) separados por espaço:").pack(anchor="w", pady=(6, 0))
        self.entrada_pontos = tk.Text(self.painel, width=40, height=4)
        self.entrada_pontos.insert("1.0", "(1,2.1) (2,3.9) (3,6.2) (4,7.8) (5,10.1)")
        self.entrada_pontos.pack(anchor="w")

        tk.Button(self.painel, text="Mostrar gráfico dos pontos",
                  command=self.carregar_pontos).pack(anchor="w", pady=(4, 12))

        tk.Label(self.painel, text="Opções de Regressão:").pack(anchor="w")
        for codigo in MODELOS:
            tk.Radiobutton(self.painel, text=f"{codigo} - {MODELOS[codigo]}",
                           variable=self.opcao, value=codigo).pack(anchor="w")
        tk.Button(self.painel, text="Calcular regressão", font=("Calibri", 12),
                  command=self.calcular_regressao).pack(anchor="w", pady=(6, 0))

        tk.Label(self.painel, textvariable=self.texto_equacao, font=("Calibri", 12),
                 wraplength=360, justify="left").pack(anchor="w", pady=(8, 0))

        tk.Label(self.painel, text="Utilizar o modelo encontrado:").pack(anchor="w", pady=(12, 0))
        linha = tk.Frame(self.painel)
        linha.pack(anchor="w")
        self.rotulo_valor = tk.Label(linha, text="x =")
        self.rotulo_valor.pack(side="left")
        self.entrada_valor = tk.Entry(linha, width=12)
        self.entrada_valor.bind("<Return>", lambda e: self.usar_modelo())
        self.entrada_valor.pack(side="left", padx=4)
        tk.Button(linha, text="Calcular", command=self.usar_modelo).pack(side="left")
        tk.Label(self.painel, textvariable=self.texto_resultado,
                 font=("Calibri", 12)).pack(anchor="w", pady=(4, 0))

    def montar_grafico(self, pai):
        figura = Figure(figsize=(5, 4), dpi=100)
        self.ax = figura.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(figura, master=pai)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def carregar_pontos(self):
        try:
            n = int(self.entrada_n.get())
        except ValueError:
            messagebox.showerror("Entrada inválida", "O número de pontos deve ser um inteiro.")
            return
        if n < 2:
            messagebox.showerror("Entrada inválida", "Informe pelo menos 2 pontos.")
            return

        try:
            pontos = ler_pontos(self.entrada_pontos.get("1.0", "end"), n)
        except ValueError as erro:
            messagebox.showerror("Entrada inválida", str(erro))
            return

        self.xs = [p[0] for p in pontos]
        self.ys = [p[1] for p in pontos]
        self.func = self.entrada_func.get().strip() or "f"
        self.var = self.entrada_var.get().strip() or "x"
        self.rotulo_valor.config(text=f"{self.var} =")

        # limpa o resultado da regressão anterior
        self.coef = None
        self.curva = None
        self.ponto_modelo = None
        self.texto_equacao.set("Equação: -")
        self.texto_resultado.set("")
        self.desenhar()

    def calcular_regressao(self):
        if not self.xs:
            messagebox.showinfo("Aviso", "Mostre o gráfico dos pontos antes de calcular a regressão.")
            return

        opcao = self.opcao.get()
        try:
            coef = calcular_coeficientes(opcao, self.xs, self.ys)

            # pontos da curva para o gráfico (200 pontos entre o menor e o maior x)
            xmin = min(self.xs)
            xmax = max(self.xs)
            curva_x = []
            curva_y = []
            for i in range(201):
                x = xmin + (xmax - xmin) * i / 200
                curva_x.append(float(x))
                curva_y.append(float(valor_modelo(opcao, coef, x)))
        except (ValueError, ArithmeticError) as erro:
            messagebox.showerror("Erro na regressão", str(erro))
            return

        self.opcao_usada = opcao
        self.coef = coef
        self.curva = (curva_x, curva_y)
        self.ponto_modelo = None
        self.texto_resultado.set("")
        self.texto_equacao.set("Equação: " + montar_equacao(opcao, coef, self.func, self.var))
        self.desenhar()

    def usar_modelo(self):
        if self.coef is None:
            messagebox.showinfo("Aviso", "Calcule uma regressão antes de utilizar o modelo.")
            return
        try:
            x = Decimal(self.entrada_valor.get().strip().replace(",", "."))
            if not x.is_finite():
                raise InvalidOperation
        except InvalidOperation:
            messagebox.showerror("Entrada inválida", f"Valor de {self.var} inválido.")
            return

        try:
            y = valor_modelo(self.opcao_usada, self.coef, x)
        except ArithmeticError:
            messagebox.showerror("Erro", "Valor fora do alcance do cálculo.")
            return

        self.texto_resultado.set(f"{self.func}({x:f}) = {y:.4f}")
        self.ponto_modelo = (float(x), float(y))
        self.desenhar()

    def desenhar(self):
        ax = self.ax
        ax.clear()
        ax.axhline(0, color="gray", linewidth=0.8)
        ax.axvline(0, color="gray", linewidth=0.8)

        if self.xs:
            ax.scatter([float(x) for x in self.xs], [float(y) for y in self.ys],
                       color="tab:red", zorder=3, label="Pontos")

        if self.curva:
            ax.plot(self.curva[0], self.curva[1], color="tab:blue",
                    label=f"Regressão {MODELOS[self.opcao_usada]}")

        if self.ponto_modelo:
            ax.scatter(*self.ponto_modelo, color="tab:green", marker="*", s=140,
                       zorder=4, label="Valor calculado")

        ax.set_xlabel(self.var)
        ax.set_ylabel(f"{self.func}({self.var})")
        ax.grid(True, alpha=0.3)
        if self.xs:
            ax.legend()
        self.canvas.draw()


def main():
    janela = tk.Tk()
    App(janela)
    janela.mainloop()


if __name__ == "__main__":
    main()
