# ============================
# CALCULADORA SIMPLES EM PYTHON COM INTERFACE GRÁFICA (TKINTER)
# ============================

# 1) IMPORTAÇÃO DA BIBLIOTECA
# tkinter (apelidado de tk) é a biblioteca que permite criar janelas, botões etc.
import tkinter as tk


# 2) CLASSE PRINCIPAL DA CALCULADORA
# Uma classe é como um "molde" que agrupa:
# - A tela da calculadora
# - Os botões
# - A lógica do que acontece quando clicamos
class Calculadora:
    # __init__ é chamada automaticamente quando criamos a calculadora
    def __init__(self, janela):
        # Guardamos a referência da janela principal
        self.janela = janela

        # Definimos o título do programa (aparece na barra superior da janela)
        self.janela.title("Calculadora Simples")

        # Define o tamanho da janela: largura x altura em pixels
        self.janela.geometry("300x400")

        # Impede o usuário de redimensionar a janela (opcional)
        self.janela.resizable(False, False)

        # Aqui vamos guardar a expressão que o usuário estiver digitando
        # Exemplo: se ele digitar 2 + 3, essa variável conterá a string "2+3"
        self.expressao = ""

        # Criamos o display (a "tela" que mostra os números)
        self.criar_display()

        # Criamos os botões (números, operações, etc.)
        self.criar_botoes()


    # 3) CRIAÇÃO DO DISPLAY (TELA)
    def criar_display(self):
        """
        Cria a parte da calculadora onde os números e resultados aparecem.
        """

        # Frame é como uma "caixinha" dentro da janela, onde colocamos outros elementos.
        frame_display = tk.Frame(self.janela)
        # Colocamos esse frame na janela. "pack" é um jeito de posicionar na tela.
        frame_display.pack(side="top", fill="both", padx=5, pady=5)

        # Label é um texto exibido na tela (no caso, nossa "tela" da calculadora).
        self.display = tk.Label(
            frame_display,
            text="0",              # Texto inicial
            anchor="e",           # "e" = east (leste) = direita. Alinha o texto à direita.
            bg="white",           # Cor de fundo
            fg="black",           # Cor do texto
            font=("Arial", 24)    # Fonte (tipo, tamanho)
        )

        # Preenche todo o espaço dentro do frame
        self.display.pack(fill="both", expand=True)


    # 4) CRIAÇÃO DOS BOTÕES
    def criar_botoes(self):
        """
        Cria os botões numéricos e de operação e organiza em um grid (tabela).
        """

        # Criamos outro frame que vai guardar os botões
        frame_botoes = tk.Frame(self.janela)
        frame_botoes.pack(side="top", fill="both", expand=True)

        # Aqui definimos os textos que aparecerão nos botões, em linhas e colunas.
        # Cada linha da lista é uma linha de botões.
        botoes = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", "C", "=", "+"]
        ]

        # Vamos percorrer a matriz de botões com dois loops:
        # - linha_idx: índice da linha (0,1,2,3)
        # - linha: a lista de botões daquela linha
        for linha_idx, linha in enumerate(botoes):
            # col_idx: índice da coluna (0,1,2,3)
            # texto_botao: texto que aparecerá no botão ("7", "8", "+", etc.)
            for col_idx, texto_botao in enumerate(linha):

                # Criamos o botão
                botao = tk.Button(
                    frame_botoes,
                    text=texto_botao,             # Texto no botão
                    font=("Arial", 18),
                    command=lambda t=texto_botao: self.ao_clicar(t)  # O que acontece ao clicar
                )

                # Colocamos o botão na posição certa da grade (grid)
                botao.grid(row=linha_idx, column=col_idx, sticky="nsew")

        # Agora, fazemos com que cada linha e coluna "cresça" igualmente
        # Isso deixa os botões com tamanhos proporcionais.
        for i in range(4):  # 4 linhas
            frame_botoes.rowconfigure(i, weight=1)
        for j in range(4):  # 4 colunas
            frame_botoes.columnconfigure(j, weight=1)


    # 5) O QUE ACONTECE QUANDO UM BOTÃO É CLICADO
    def ao_clicar(self, texto_botao):
        """
        Esta função é chamada sempre que um botão é clicado.
        O parâmetro texto_botao indica qual botão foi clicado (ex: "7", "+", "C", "=").
        """

        # Se o usuário clicou em "C" (Clear / Limpar)
        if texto_botao == "C":
            self.expressao = ""          # Apaga a expressão
            self.atualizar_display("0")  # Mostra 0 na tela

        # Se o usuário clicou em "=" (igual, calcular)
        elif texto_botao == "=":
            # Tenta calcular a expressão
            try:
                # eval converte a string em uma operação matemática
                # Exemplo: "2+3*4" -> 14
                resultado = eval(self.expressao)
                # Mostra o resultado na tela
                self.atualizar_display(str(resultado))
                # Atualiza a expressão para o resultado (para continuar calculando em cima dele)
                self.expressao = str(resultado)
            except Exception:
                # Se der erro (por exemplo, expressão vazia ou inválida), mostramos "Erro"
                self.atualizar_display("Erro")
                self.expressao = ""

        # Se for qualquer outro botão (número ou operação)
        else:
            # Adicionamos o texto do botão à expressão
            self.expressao += texto_botao
            # Atualizamos o display com a expressão atual
            self.atualizar_display(self.expressao)


    # 6) FUNÇÃO PARA ATUALIZAR O DISPLAY
    def atualizar_display(self, texto):
        """
        Atualiza o texto mostrado no display da calculadora.
        """
        self.display.config(text=texto)


# 7) CÓDIGO QUE INICIA O PROGRAMA
# Essa parte só é executada se rodarmos este arquivo diretamente (python calculadora.py)
if __name__ == "__main__":
    # tk.Tk() cria a janela principal
    janela = tk.Tk()

    # Criamos uma instância (um "objeto") da nossa calculadora, passando a janela
    app = Calculadora(janela)

    # mainloop mantém a janela aberta, esperando cliques, entradas etc.
    janela.mainloop()
