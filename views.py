import sqlite3 as lite

# Criando conexao
con = lite.connect('database.db')

# Funcoes de Insercao

## Inserir categorias
def insert_category(i):
    with con:
        cur = con.cursor() ### Criacao do cursosr para navegar no banco
        query = "INSERT INTO Categories (name) VALUES (?)" ### Query SQL para inserir uma nova categoria na tabela Categories.
        cur.execute(query,i)

## Inserir Receitas
def insert_revenue(i):
    with con:
        cur = con.cursor() ### Criacao do cursosr para navegar no banco
        query = "INSERT INTO Revenues (category, added_on, value) VALUES (?,?,?)" ### Query SQL para inserir uma nova receita na tabela Receitas (Obs: a cada valor adicionado, adiciona-se mais uma interrogacao ao VALUES).
        cur.execute(query,i)

## Inserir Gastos
def insert_expenses(i):
    with con:
        cur = con.cursor() ### Criacao do cursosr para navegar no banco
        query = "INSERT INTO Expenses (category, picked_up_on, value) VALUES (?,?,?)" ### Query SQL para inserir um novo gasto na tabela Gastos (Obs: a cada valor adicionado, adiciona-se mais uma interrogacao ao VALUES).
        cur.execute(query,i)

# Funcoes para deletar

## Deletar Receitas
def delete_revenues(i):    
    with con:
        cur = con.cursor()
        query = "DELETE FROM Revenues WHERE id=?" ### Query SQL para deletar uma receita atraves do ID
        cur.execute(query, i)

## Deletar Gastos
def delete_expenses(i):    
    with con:
        cur = con.cursor()
        query = "DELETE FROM Expenses WHERE id=?" ### Query SQL para deletar um gasto atraves do ID 
        cur.execute(query, i)

# Funcoes para ver dados

## Ver Categorias
def view_categories():
    list_items = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Categories") ### Executa diretamente uma Query que seleciona todos os valores de uma tabela
        row = cur.fetchall() ### Busca e armazena todas as linhas retornadas pela consulta acima
        for r in row: ### Loop para adicionar todas as linha da tabela como valores para uma lista
            list_items.append(r)

    return list_items

## Ver Receitas    
def view_revenues():
    list_items = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Revenues") ### Executa diretamente uma Query que seleciona todos os valores de uma tabela
        row = cur.fetchall() ### Busca e armazena todas as linhas retornadas pela consulta acima
        for r in row: ### Loop para adicionar todas as linha da tabela como valores para uma lista
            list_items.append(r)

    return list_items

## Ver Gastos
def view_expenses():
    list_items = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Expenses") ### Executa diretamente uma Query que seleciona todos os valores de uma tabela
        row = cur.fetchall() ### Busca e armazena todas as linhas retornadas pela consulta acima
        for r in row:
            list_items.append(r) ### Loop para adicionar todas as linha da tabela como valores para uma lista

    return list_items


# TODO
# [ ] Buscar categoria pelo nome
# [ ] Buscar valores por intervalo de datas
# [ ] Atualizar nome de uma categoria
# [ ] Atualizar uma receita
# [ ] Atualizar uma despesa
# [ ] Ordenar consultas por data ou valor
# [ ] Criar função para calcular total de receitas
# [ ] Criar função para calcular total de despesas
# [ ] Criar função para calcular saldo
# [ ] Evitar repetição de código nas funções view_*
# [ ] Evitar repetição de código nas funções delete_*
# [ ] Padronizar nomes das funções (Revenue x Revenues)
# [ ] Adicionar tratamento de exceções (try/except)
# [ ] Adicionar docstrings às funções
# [ ] Fechar conexão corretamente quando a aplicação encerrar