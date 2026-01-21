import pandas as pd
import pywhatkit as kit
import time
import re
from datetime import datetime
import re


def formatar_telefone(numero):

    numero = str(numero)

    numero = re.sub(r'\D', '', numero)

    if len(numero) < 10:
        return None

    if numero.startswith("55"):
        return f"+{numero}"

    return f"+55{numero}"


df = pd.read_csv(
    "clientes.csv",
    sep=";",
    skiprows=3,
    encoding="latin1"
)


df["Último atendimento"] = pd.to_datetime(
    df["Último atendimento"],
    dayfirst=True,
    errors="coerce"
)

hoje = datetime.now()


def formatar_telefone(telefone):
    if pd.isna(telefone):
        return None

    telefone = str(telefone)
    telefone = re.sub(r"\D", "", telefone)

    if len(telefone) < 10:
        return None

    if telefone.startswith("55"):
        return f"+{telefone}"

    return f"+55{telefone}"


for _, row in df.iterrows():
    nome = row["Nome Cliente"]
    ultima_data = row["Último atendimento"]
    telefone = formatar_telefone(row["Contato"])

    if telefone is None or pd.isna(ultima_data):
        continue

    dias_sem_vir = (hoje - ultima_data).days

    if dias_sem_vir >= 30:
        mensagem = (
            f"Fala {nome}! Tudo bem?\n\n"
            f"Vi que faz um tempinho que você não aparece na barbearia ✂️\n"
            f"Essa semana estou com horários bons, se quiser agendar, me chama! 😉"
        )
        print(nome, telefone)
        try:
            kit.sendwhatmsg_instantly(
                phone_no=telefone,
                message=mensagem,
                wait_time=30,
                tab_close=False
            )
            time.sleep(20)

        except Exception as e:
            print(f"Erro ao enviar para {nome}: {e}")
