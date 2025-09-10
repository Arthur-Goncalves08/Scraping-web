import requests
from bs4 import BeautifulSoup
import pandas as pd
from dotenv import load_dotenv
import os
import pyodbc

load_dotenv()

#Estrutura para requisição
URL="http://books.toscrape.com/"
header={"user-agent": 
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"}
#\----------------------------------------\
#requisição 
lista_livros=[]
try: 
    response=requests.get(URL,headers=header,timeout=10)
    response.raise_for_status()
    #Obtenção de arquivo html Bruto,leitura com  html.parser
    soup=BeautifulSoup(response.content,"html.parser")

    #Extração
    livros=soup.find_all("article",class_="product_pod")

    for livro in livros:
        try:
            titulo=livro.find("h3").find("a")["title"]
            preco=livro.find("p",class_="price_color").text.strip()
            #retira o texto escrito do avaliador em estrelas EX: "Two"
            avaliacao_texto = livro.find("p", class_="star-rating")["class"][1]
            #Cria um dicionario para cada avaliação
            mapa_avaliacao = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
            #Busca do valor em string trocando ele pelo valor no dicionario. 
            # zero será o valor padrão caso não ache o dicionario
            avaliacao_num = mapa_avaliacao.get(avaliacao_texto, 0)
            #Arquivamento dos dados 
            dados_livro={
                "Titulo": titulo,
                "Preco": preco, 
                "Avaliacao": avaliacao_num
            }
            lista_livros.append(dados_livro)
        except(AttributeError,KeyError,IndexError) as e:
            print(f"ERRO ao extrair dados do Livro: {e}")
            continue

    print(f"Foram Extraidos {len(lista_livros)} Livros da web.")

except requests.exceptions.RequestException as e:
    print(f"Erro ao fazer a requisição HTTP: {e}")

#TRATAMENTO DOS DADOS 
df_final = pd.DataFrame() 
if lista_livros:
    df=pd.DataFrame(lista_livros)
    print("DataFrame Criado!")
    #retira o simbolo da string de preço e converte para float
    df["Preco"]=df["Preco"].str.replace("£",'').astype(float)
    #Criação da coluna Data da extração Formatada
    df["Data_Coleta"]=pd.to_datetime("now", utc=True).strftime('%Y-%m-%d')

    # Reordenação para inserção
    df_final = df[['Titulo', 'Preco', 'Avaliacao', 'Data_Coleta']]

    print(f"\nInformação do DataFrame Finalizado:")
    print(df_final.info())
else:
    print("Dados Não Foram Coletados para processar.")

#CONEXÃO E INSERÇÃO NO BANCO DE DADOS

conexao = None
cursor = None
# Só tenta conectar se o dataframe não estiver vazio
if not df_final.empty:
    try:
        #Credenciais
        HOST_SQL_SERVER=os.getenv('HOST_SQL_SERVER')
        USER_SQL_SERVER=os.getenv('USER_SQL_SERVER')
        SENHA_SQL_SERVER=os.getenv('SENHA_SQL_SERVER')
        DataBase="ScrapingDB"

        conexao_str=(
            f'DRIVER={{ODBC Driver 17 for SQL Server}};'
            f'SERVER={HOST_SQL_SERVER};'
            f'DATABASE={DataBase};'
            f'UID={USER_SQL_SERVER};'
            f'PWD={SENHA_SQL_SERVER};'
            )
        conexao=pyodbc.connect(conexao_str)
        cursor=conexao.cursor()
        print("Conexão com o SQL Server bem-sucedida")

        sql_insert='INSERT INTO Livros (Titulo, Preco, Avaliacao, Data_Coleta) VALUES (?, ?, ?, ?)'

        
        dados_para_inserir = [tuple(row) for row in df_final.to_numpy()]
        
        cursor.executemany(sql_insert, dados_para_inserir)
        conexao.commit()
        print(f"{len(dados_para_inserir)} registros inseridos com sucesso!")

    except pyodbc.Error as ex:
        sqlstate = ex.args[0]
        print(f"Erro ao conectar ou inserir dados no SQL Server: {sqlstate}")
        print(ex)

    finally:
       
        if cursor:
            cursor.close()
            print("Cursor Fechado")
        if conexao:
            conexao.close()
            print("Conexão Com BANCO DE DADOS fechada")
else:
    print("Nenhum dado para inserir no banco de dados.")