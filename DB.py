# Importando SQLite
import sqlite3 as lite

# Criando conexao
con = lite.connect('database.db')

# Criando tabelas

## Criando Tabela de Categoria
with con:  ### Gerencia a transação automaticamente: faz commit() se tudo der certo ou rollback() em caso de erro.
    cur = con.cursor() ### Variavel responsavel por navegar no banco.
    cur.execute("""CREATE TABLE Categories
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT)""") ### Criando uma tabela de categorias e usando o cursor para executar o comando no banco.
    
## Criando Tabela de Receitas
with con:
    cur = con.cursor()
    cur.execute("""CREATE TABLE Revenues
                (id INTEGER PRIMARY KEY AUTOINCREMENT, category TEXT, 
                added_on DATE, value DECIMAL)""") ### Criando uma tabela de receitas
    
## Criando Tabela de Gastos    
with con:
    cur = con.cursor()
    cur.execute("""CREATE TABLE Expenses
                (id INTEGER PRIMARY KEY AUTOINCREMENT, category TEXT, picked_up_on DATE, value DECIMAL)""") ### Criando uma tabela de gastos
    

    
# TODO: 
# [] Alterar a coluna 'category' para 'category_id'.
# [] Criar uma chave estrangeira para a tabela Category e que conecte entre o Revenue (Receita) e Expense (Gastos)
# [] Revisitar o codigo inteiro antes de fazer as alteracoes no banco para nao quebrar as funcionalidades da aplicacao.