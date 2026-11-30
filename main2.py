# Software de Álgebra Linear - Soma das Áreas de Triângulos
# Autores: Gabriel Braga, João Paulo Dias, Jean Kaio, Kairo Nogueira e Samuel Ícaro.

from decimal import Decimal, getcontext, InvalidOperation
import tkinter as tk
from tkinter import messagebox

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# casas significativas das operações com Decimal
getcontext().prec = 10

AUTORES = ("Desenvolvido pelos alunos: Gabriel Braga, João Paulo Dias,\n"
           "Jean Kaio, Kairo Nogueira e Samuel Ícaro.")

CORES = ["tab:blue", "tab:red", "tab:green", "tab:orange", "tab:purple", "tab:brown"]


# transforma um ponto em texto, ex.: '(1,2)', em (Decimal('1'), Decimal('2'))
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


# regras de entrada de dados: exatamente 3 pontos separados por espaço
def ler_triangulo(texto):
    pedacos = texto.split()
    if len(pedacos) != 3:
        raise ValueError("Informe exatamente 3 pontos, ex.: (1,2) (3,4) (2,2).")
    return [ler_ponto(p) for p in pedacos]


# regra de Sarrus na matriz 3x3 (pontos nas linhas e 1 na terceira coluna)
def determinante(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    return ((x1 * y2 * 1) + (y1 * 1 * x3) + (1 * x2 * y3)
            - ((1 * y2 * x3) + (x1 * 1 * y3) + (y1 * x2 * 1)))


# área = |det| / 2
def area_triangulo(p1, p2, p3):
    return abs(determinante(p1, p2, p3)) / 2


class App:
    def __init__(self, janela):
        self.janela = janela
        janela.title("Software de Álgebra Linear")
        janela.geometry("960x700")

        # cada item: (texto digitado, pontos, área)
        self.triangulos = []
        self.texto_total = tk.StringVar(value="Soma das áreas: -")

        self.montar_interface()
        self.desenhar()

    def montar_interface(self):
        tk.Label(self.janela, text="Bem vindo ao Software Vetorial!",
                 font=("Calibri", 20)).pack(pady=(8, 0))
        tk.Label(self.janela, text="Trabalho 2: Soma da Área de Triângulos",
                 font=("Calibri", 18)).pack(pady=(0, 0))
        tk.Label(self.janela, text=AUTORES, font=("Calibri", 10)).pack()

        corpo = tk.Frame(self.janela)
        corpo.pack(fill="both", expand=True, padx=10, pady=10)

        self.painel = tk.Frame(corpo)
        self.painel.pack(side="left", fill="y", padx=(0, 10))

        area_grafico = tk.Frame(corpo)
        area_grafico.pack(side="right", fill="both", expand=True)

        self.montar_painel()
        self.montar_grafico(area_grafico)

    def montar_painel(self):
        tk.Label(self.painel, text="Triângulo: (x,y) (x,y) (x,y)").pack(anchor="w")
        self.entrada_triangulo = tk.Entry(self.painel, width=36)
        self.entrada_triangulo.insert(0, "(0,0) (4,0) (0,3)")
        self.entrada_triangulo.bind("<Return>", lambda e: self.adicionar())
        self.entrada_triangulo.pack(anchor="w")
        tk.Button(self.painel, text="Adicionar triângulo",
                  command=self.adicionar).pack(anchor="w", pady=(4, 12))

        tk.Label(self.painel, text="Triângulos adicionados").pack(anchor="w")
        self.lista = tk.Listbox(self.painel, height=10, width=44, exportselection=False)
        self.lista.pack(anchor="w")

        botoes = tk.Frame(self.painel)
        botoes.pack(anchor="w", pady=4)
        tk.Button(botoes, text="Remover selecionado",
                  command=self.remover).pack(side="left")
        tk.Button(botoes, text="Limpar",
                  command=self.limpar).pack(side="left", padx=(6, 0))

        tk.Button(self.painel, text="Calcular soma",
                  font=("Calibri", 12),
                  command=self.calcular_soma).pack(anchor="w", pady=(10, 0))
        tk.Label(self.painel, textvariable=self.texto_total,
                 font=("Calibri", 12)).pack(anchor="w", pady=(6, 0))

    def montar_grafico(self, pai):
        figura = Figure(figsize=(5, 4), dpi=100)
        self.ax = figura.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(figura, master=pai)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def adicionar(self):
        texto = " ".join(self.entrada_triangulo.get().split())
        try:
            pontos = ler_triangulo(texto)
            area = area_triangulo(*pontos)
        except (ValueError, ArithmeticError) as erro:
            messagebox.showerror("Entrada inválida", str(erro))
            return
        self.triangulos.append((texto, pontos, area))
        self.atualizar_lista()

    def remover(self):
        selecionados = self.lista.curselection()
        if selecionados:
            del self.triangulos[selecionados[0]]
            self.atualizar_lista()

    def limpar(self):
        self.triangulos.clear()
        self.atualizar_lista()

    def atualizar_lista(self):
        self.lista.delete(0, "end")
        for i, (texto, _, area) in enumerate(self.triangulos, start=1):
            self.lista.insert("end", f"{i}. {texto}  ->  Área = {area:f}")
        # a soma anterior ficou desatualizada
        self.texto_total.set("Soma das áreas: -")
        self.desenhar()

    def calcular_soma(self):
        if not self.triangulos:
            messagebox.showinfo("Aviso", "Adicione pelo menos um triângulo à lista.")
            return
        total = sum(area for _, _, area in self.triangulos)
        self.texto_total.set(f"Soma das áreas: {total:f}")

    def desenhar(self):
        ax = self.ax
        ax.clear()
        ax.axhline(0, color="gray", linewidth=0.8)
        ax.axvline(0, color="gray", linewidth=0.8)

        for i, (_, pontos, area) in enumerate(self.triangulos):
            cor = CORES[i % len(CORES)]
            fechado = pontos + [pontos[0]]
            xs = [float(p[0]) for p in fechado]
            ys = [float(p[1]) for p in fechado]
            ax.fill(xs, ys, color=cor, alpha=0.2)
            ax.plot(xs, ys, marker="o", color=cor, label=f"T{i + 1} (área {area:f})")

        ax.set_aspect("equal", adjustable="datalim")
        ax.grid(True, alpha=0.3)
        if self.triangulos:
            ax.legend()
        self.canvas.draw()


def main():
    janela = tk.Tk()
    App(janela)
    janela.mainloop()


if __name__ == "__main__":
    main()
