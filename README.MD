# 📚 Web Scraping integrado com SQL Server

<p align="center">
  <img src="imagens/perfil_git.jpg" alt="Logo" width="120px" style="border-radius: 50%;">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/MADE%20BY-Arthur%20Gonçalves-black?style=flat&logo=vercel&logoColor=white" alt="Made by Arthur Gonçalves">
</p>

---

## 📖 Descrição do Projeto
Este projeto realiza **raspagem de dados (Web Scraping)** no site [Books to Scrape](http://books.toscrape.com/), extrai informações sobre livros (título, preço e avaliação) e armazena os resultados diretamente em um **banco de dados SQL Server**.

O processo inclui:
- Extração de dados via **requests + BeautifulSoup**  
- Estruturação e limpeza com **Pandas**  
- Conversão de dados (preço em float, estrelas em valor numérico)  
- Inserção em banco de dados **SQL Server via pyodbc**  
- Automação da criação do banco/tabelas via script SQL  

---

## ✨ Funcionalidades
-  **Web Scraping** dos livros (título, preço, avaliação)  
-  **Tratamento de dados** (conversões e formatação com Pandas)  
-  **Persistência** no SQL Server com credenciais seguras via `.env`  
-  Inclusão de coluna com a **data da coleta**  
-  Script SQL para criação automática de banco, tabelas e permissões  

---

## 🚀 Tecnologias Utilizadas
- **Linguagem**: Python 3  
- **Banco de Dados**: SQL Server  

**Bibliotecas Python**:  
- `requests` → Requisições HTTP  
- `beautifulsoup4` → Parsing HTML  
- `pandas` → Estruturação e limpeza de dados  
- `pyodbc` → Conexão com SQL Server  
- `python-dotenv` → Gerenciamento de variáveis de ambiente  
- `SQLAlchemy` → ORM para sincronização com o banco  

---

## ⚙️ Instalação e Configuração

## 1. Preparar o Ambiente Python
Recomenda-se utilizar **ambiente virtual**:

```bash
# 1. Cria o ambiente virtual
python -m venv venv

# 2. Ativa o ambiente
.\venv\Scripts\activate

# 3. Instala as dependências
pip install -r requirements.txt
```
# Instalar dependências
```bash
pip install -r requirements.txt
```
## 2. Configurar o Banco de Dados SQL Server
Este projeto utiliza autenticação mista (SQL Server + Windows).

Passos:

1.Ative a autenticação mista no SQL Server.

1.Crie um usuário com permissões de db_datareader e db_datawriter.

1.Execute o conteúdo de registro.txt para:

    - Criar o banco ScrapingDB

    - Criar a tabela Livros

    - Atribuir permissões ao usuário web_scraping

## 3. Configurar Conexão com o ORM (SQLAlchemy)
Para sincronizar os scripts Python com o SQL Server, utilize strings de conexão.
Exemplo (conexao.py):

```
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

USER = os.getenv("USER_SQL_SERVER")
PASSWORD = os.getenv("SENHA_SQL_SERVER")
HOST = os.getenv("HOST_SQL_SERVER")

connection_string = f"mssql+pyodbc://{USER}:{PASSWORD}@{HOST}/ScrapingDB?driver=ODBC+Driver+17+for+SQL+Server"
engine = create_engine(connection_string)
```
## 4. Arquivo .env

__Crie um arquivo .env na raiz do projeto com as credenciais:__

```
'HOST_SQL_SERVER'
'USER_SQL_SERVER'
'SENHA_SQL_SERVER'
```
## Como Executar
__Com tudo configurado, execute o script principal:__

```
python raspagem.py
```
O terminal exibirá logs sobre:

    * Extração dos dados
    * Conexão com o banco
    * Inserção dos registros

## Estrutura do Projeto
```bash
📁 WebScraping-SQLServer
├── raspagem.py          # Script principal
├── conexao.py           # Conexão via SQLAlchemy
├── registro.txt         # Script SQL para criação de DB/Tabela
├── requirements.txt     # Dependências do projeto
├── .env                 # Credenciais 
└── README.md            # Documentação
```
## Troubleshooting
❌ Erro de conexão com o SQL Server → Verifique autenticação mista e credenciais do .env.

❌ Bibliotecas não encontradas → Execute pip install -r requirements.txt no ambiente virtual.

❌ Tabela não encontrada → Certifique-se de que executou registro.txt corretamente.
___

# Autor
Arthur Gonçalves – @[Arthur Gonçalves](https://github.com/Arthur-Goncalves08)
