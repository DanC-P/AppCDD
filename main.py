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
frame_gra_pie = Frame(frameMiddle, width=500, height=250, bg=co2) ## Cria o Frame responsavel por ter o grafico de pizza
frame_gra_pie.place(x=415, y=5)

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

# Função para graficos de barra
def graphic_bar():
    categories_list = ['Renda', 'Despesas', 'Saldo']
    values_list = [3000, 2000, 6236]

    ## Instancia a figura e atribui os objetos do eixo
    figure = plt.Figure(figsize=(4, 3.45), dpi=60)
    ax = figure.add_subplot(111)

    ax.bar(categories_list, values_list, color=colors, width=0.9) ### Distribui os valores e categorias, alem de definir a cor e largura entre eles.

    ## Cria uma lista para coletar os dados do plt.patches
    
    c = 0 ### Inicializa um contador para acessar os valores da lista

    for i in ax.patches: ## Percorre cada barra do gráfico para adicionar o valor acima dela
        ax.text(i.get_x()-.001, i.get_height()+5, str("{:,.0f}".format(values_list[c])), fontsize=17, fontstyle='italic', verticalalignment='bottom', color='dimgrey')
        c += 1
    
    ax.set_xticklabels(categories_list, fontsize=16) ### Define os nomes exibidos no eixo X
    
    ax.patch.set_facecolor('#ffffff') ### Define a cor de fundo da área do gráfico

    ## Personaliza a borda inferior do gráfico
    ax.spines['bottom'].set_color('#CCCCCC')
    ax.spines['bottom'].set_linewidth(1)

    ## Remove a espessura das bordas superior e direita
    ax.spines['right'].set_linewidth(0)
    ax.spines['top'].set_linewidth(0)

    ## Personaliza a borda esquerda do gráfico
    ax.spines['left'].set_color('#CCCCCC')
    ax.spines['left'].set_linewidth(1)

    ## Oculta as bordas superior, direita e esquerda
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)

    ax.tick_params(bottom=False, left=False) ### Remove as marcações (ticks) dos eixos X e Y

    ax.set_axisbelow(True) ### Mantém os elementos do gráfico acima da grade

    ## Desativa as linhas de grade dos eixos Y e X
    ax.yaxis.grid(False, color='#EEEEEE')
    ax.xaxis.grid(False)

    canva = FigureCanvasTkAgg(figure, frameMiddle) ### Cria o canvas do Matplotlib dentro da janela Tkinter

    canva.get_tk_widget().place(x=10, y=70) ### Posiciona o gráfico no Frame do meio

# Funcao de resumo total
def general_summary():
    value = [500,600,420]

    # Primeira linha
    l_row = Label(frameMiddle, text="", width=215, height=1, anchor=NW, font=('Arial 1'), bg='#545454')
    l_row.place(x=309, y=52)
    l_summary = Label(frameMiddle, text="Total Renda Mensal      ".upper(), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83A9E6')
    l_summary.place(x=309, y=35)
    l_summary = Label(frameMiddle, text="R$ {:,.2f}".format(value[0]), anchor=NW, font=('arial 17'), bg=co1, fg='#545454')
    l_summary.place(x=309, y=70)

    #Segunda linha
    l_row = Label(frameMiddle, text="", width=215, height=1, anchor=NW, font=('Arial 1'), bg='#545454')
    l_row.place(x=309, y=132)
    l_summary = Label(frameMiddle, text="Total Despesas Mensais  ".upper(), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83A9E6')
    l_summary.place(x=309, y=115)
    l_summary = Label(frameMiddle, text="R$ {:,.2f}".format(value[1]), anchor=NW, font=('arial 17'), bg=co1, fg='#545454')
    l_summary.place(x=309, y=150)

    #Terceira linha
    l_row = Label(frameMiddle, text="", width=215, height=1, anchor=NW, font=('Arial 1'), bg='#545454')
    l_row.place(x=309, y=207)
    l_summary = Label(frameMiddle, text="Total Saldo da Caixa      ".upper(), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83A9E6')
    l_summary.place(x=309, y=190)
    l_summary = Label(frameMiddle, text="R$ {:,.2f}".format(value[2]), anchor=NW, font=('arial 17'), bg=co1, fg='#545454')
    l_summary.place(x=309, y=220)

# Funcao grafico pie
def graphic_pie():
    figure = plt.Figure(figsize=(5,3), dpi=90) ## Cria uma figura do Matplotlib e define seu tamanho
    ax = figure.add_subplot(111) ## Adiciona uma área para desenhar o gráfico
    values_list = [345,225,534] ## Lista com os valores que serão representados no gráfico
    categories_list = ['Renda', 'Despesa', 'Saldo'] ## Lista com as categorias correspondentes aos valores
    explode = [] ## Cria uma lista para destacar levemente cada fatia do gráfico

    for i in categories_list:
        explode.append(0.05)

    ax.pie(values_list, explode=explode, wedgeprops=dict(width=0.2), autopct='%1.1f%%', colors=colors, shadow=True, startangle=90) ## Gera um gráfico de pizza em formato de rosca
    ax.legend(categories_list, loc='center right', bbox_to_anchor=(1.55, 0.50)) ## Adiciona a legenda ao lado direito do gráfico
    canva_category = FigureCanvasTkAgg(figure, frame_gra_pie) ## Insere o gráfico na interface Tkinter
    canva_category.get_tk_widget().grid(row=0, column=0) ## Insere o gráfico na interface Tkinter

# Inicia a função de porcentagem do programa
percentage()
# Inicia a função de grafico de barra
graphic_bar()
# Inicia a funcao de resumo geral
general_summary()
# Inicia a funcao de grafico de pizza
graphic_pie()
# Inicia o loop principal da interface gráfica
window.mainloop()  ## Mantém a janela aberta e processa os eventos (cliques, teclado, etc.).

#TODO:
# [] Avaliar uso do ttkbootstrap para modernizar a aparência da GUI.
# [] Melhorar identidade visual da interface (cores, fontes e espaçamentos).