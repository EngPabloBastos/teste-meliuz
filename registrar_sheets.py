"""Código python para registrar os testes na planilha. 
Planilha está publica para qualquer pessoa com o link acessar, além de também conter o cliente email (que está no credentials) """
import gspread
from google.oauth2.service_account import Credentials
import pandas as pd

# Configurações de acesso as planilhas
#Nome da planilha: Meliuz sheet teste AB
# ID - 1tuHcqpWGJHKou55jxUh3vYC4P49O5JgpQwvg8NN7pos
CREDENCIAIS_ARQ = "credentials.json"
ID_PLANILHA = "1tuHcqpWGJHKou55jxUh3vYC4P49O5JgpQwvg8NN7pos"
CSV_PATH = "relatorios/registro_testes_ab.csv"
SHEET_NAME = "Página1"

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def conectar_planilha():
    creds = Credentials.from_service_account_file(CREDENCIAIS_ARQ, scopes=SCOPES)
    cliente = gspread.authorize(creds)
    planilha = cliente.open_by_key(ID_PLANILHA)
    return planilha.worksheet(SHEET_NAME)


def registrar():
    df = pd.read_csv(CSV_PATH)

    aba = conectar_planilha()
    aba.clear()

    # cabeçalho e linhas, tudo convertido pra string pra evitar erro de tipo
    df = df.fillna("")
    dados = [df.columns.tolist()] + df.astype(str).values.tolist()
    aba.update(dados)

    print(f"{len(df)} teste(s) registrado(s) na planilha com sucesso.")


if __name__ == "__main__":
    registrar()