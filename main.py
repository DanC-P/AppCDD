# Importando Bibliotecas
from tkinter import *
from tkinter import Tk, ttk ## Redundancia para destacar a importacao do Tk e ttk

# Importando Pillow
from PIL import Image, ImageTk

# Importando barra de progresso do Tkinter
from tkinter.ttk import Progressbar

# Importando graficos do Matplotlib
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

# Cores pre-definidas
co0 = "#2e2d2b"  # Preta
co1 = "#feffff"  # branca
co2 = "#4fa882"  # verde
co3 = "#38576b"  # valor
co4 = "#403d3d"   # letra
co5 = "#e06636"   # - profit
co6 = "#038cfc"   # azul
co7 = "#3fbfb9"   # verde
co8 = "#263238"   # + verde
co9 = "#DADADA"   # + verde

colors = ['#5588bb', '#66bbbb','#99bb55', '#ee9944', '#444466', '#bb5555']

# Criação da janela principal da aplicação
window = Tk()  ## Instancia a janela principal do Tkinter.
window.title()  ## Define o título exibido na barra superior da janela.
window.geometry('900x650')  ## Define as dimensões iniciais da janela (largura x altura).
window.configure(background=co9)  ## Altera a cor de fundo da janela utilizando a variável 'co9'.
window.resizable(width=FALSE, height=FALSE)  ## Impede que o usuário altere o tamanho da janela.

# Configuração do estilo visual dos widgets ttk
style = ttk.Style(window)  ## Cria um objeto responsável pela aparência dos componentes ttk.
style.theme_use("clam")  ## Aplica o tema visual "clam" aos widgets ttk da aplicação.

# Criação de Frames para divisão de Tela

frameTop = Frame(window, width=1043, height=50, bg=co1, relief="flat") ## Criando um objeto Frame para ficar no topo da aplicacao
frameTop.grid(row=0,column=0) ## Posicionando o Frame na linha 0 coluna 0

frameMiddle = Frame(window, width=1043, height=361, bg=co1, pady=20, relief="raised") ## Cria o Frame central da aplicação, com espaçamento interno e borda elevada.
frameMiddle.grid(row=1,column=0, pady=1, padx=0, sticky=NSEW) ## Posiciona o Frame na segunda linha da janela usando o Grid.

frameBottom = Frame(window, width=1043, height=300, bg=co1, relief="flat") ## Cria o Frame inferior da aplicação.
frameBottom.grid(row=2,column=0, pady=0, padx=10, sticky=NSEW) ## Posiciona o Frame na terceira linha da janela usando o Grid.

# Trabalhando no frame Top

## Acessando a imagem
app_img = Image.open('log.png') ### Atribuindo a imagem log a variavel app_img
app_img = app_img.resize((45, 45)) ### Ajustando o tamanho da imagem, 45x45px
app_img = ImageTk.PhotoImage(app_img)

app_logo = Label(frameTop, image=app_img, text=" Controle de Despesas", width=900, compound=LEFT, padx=5, relief=RAISED, anchor=NW, font=('Verdana 20 bold'), bg=co1, fg=co4) ### Posiciona o Frame na terceira linha da janela usando o Grid.
app_logo.place(x=0, y=0) ### Posiciona o cabeçalho no canto superior esquerdo do Frame.

# Trabalhando no Frame Middle

## Porcentagem

def percentage():
    l_name = Label(frameMiddle, text="Porcentagem da Receita Gasta", height=1, anchor=NW, font=('Verdana 12'), bg=co1, fg=co4) ### Criando o Label no frame do meio
    l_name.place(x=7, y=5)

    
    style = ttk.Style() ### Instanciando o Estilo
    style.theme_use('default') ### Mantendo o tema original da barra
    style.configure('black.Horizontal.TProgressbar', background='#DAED6B') ### Configurando a cor da barra
    style.configure('TProgressbar', thickness=25) ### Configurando a largura da barra
    
    bar = Progressbar(frameMiddle, length=180, style='black.Horizontal.TProgressbar') ### Instanciando a barra de progresso junto do estilo configurado
    bar.place(x=10, y=35)
    bar['value'] = 50 ### Aplicando 50% de valor para a barra de progresso

    value = 50

    l_percent = Label(frameMiddle, text="{:,.2f}%".format(value), anchor=NW, font=('Verdana 12'), bg=co1, fg=co4) ### Criando o Label da porcentagem da barra no frame do meio
    l_percent.place(x=200, y=35)




# Inicia a função de porcentagem do programa
percentage()
# Inicia o loop principal da interface gráfica
window.mainloop()  ## Mantém a janela aberta e processa os eventos (cliques, teclado, etc.).

#TODO:
# [] Avaliar uso do ttkbootstrap para modernizar a aparência da GUI.
# [] Melhorar identidade visual da interface (cores, fontes e espaçamentos).