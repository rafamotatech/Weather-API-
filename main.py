
import datetime
import os

import pandas as pd
import requests

from exibicao import exibir_clima, exibir_estatisticas


def validar_numero(valor):
    if isinstance(valor, (int, float)) and not isinstance(valor, bool):
        return valor
    else:
        return None


def executar():

    # DADOS SIMULADOS PARA TESTES
    dados_teste = {
        "current": {
            "time": "2026-11-25T16:00",
            "temperature_2m": 27.5,
            "relative_humidity_2m": 68,
            "apparent_temperature": 29.1,
            "wind_speed_10m": 12.4
        },
        "hourly": {
            "precipitation_probability": [70]
        }
    }

    # CONSULTA À API
    url = "https://api.open-meteo.com/v1/forecast"

    parametros = {
        "latitude": -23.5505,
        "longitude": -46.6333,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "wind_speed_10m"
        ),
        "hourly": "precipitation_probability",
        "timezone": "America/Sao_Paulo"
    }

    dados_reais = False

    try:
        resposta = requests.get(url, params=parametros, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()
        dados_reais = True

        print("A API foi consultada com sucesso e os dados foram recebidos!")

    except requests.exceptions.JSONDecodeError:
        print("Erro: a resposta da API não está em um formato JSON válido.")
        dados = dados_teste

    except requests.exceptions.Timeout:
        print("Erro: a API demorou muito para responder.")
        dados = dados_teste

    except requests.exceptions.HTTPError:
        print("Erro HTTP ao consultar a API.")
        dados = dados_teste

    except requests.exceptions.RequestException:
        print("Erro de conexão ao consultar a API.")
        dados = dados_teste

    

    # EXTRAÇÃO DOS DADOS
    atual = dados.get("current", {})
    horario = atual.get("time")

    temperatura = validar_numero(atual.get("temperature_2m"))
    umidade = validar_numero(atual.get("relative_humidity_2m"))
    sensacao_termica = validar_numero(atual.get("apparent_temperature"))
    velocidade = validar_numero(atual.get("wind_speed_10m"))

    # PROBABILIDADE DE CHUVA
    dados_horarios = dados.get("hourly", {})
    probabilidades = dados_horarios.get("precipitation_probability")

    if isinstance(probabilidades, list) and len(probabilidades) > 0:
        probabilidade_chuva = validar_numero(probabilidades[0])
    else:
        probabilidade_chuva = None

    if probabilidade_chuva is None:
        classificacao_chuva = "Indisponível"
    elif probabilidade_chuva > 60:
        classificacao_chuva = "Alta"
    elif probabilidade_chuva >= 31:
        classificacao_chuva = "Moderada"
    else:
        classificacao_chuva = "Baixa"

    # FORMATAÇÃO DO HORÁRIO
    if horario:
        try:
            horario_formatado = datetime.datetime.strptime(
                horario, "%Y-%m-%dT%H:%M"
            ).strftime("%d/%m/%Y às %H:%M")
        except ValueError:
            horario_formatado = horario
    else:
        horario_formatado = None

    # ORGANIZAÇÃO DOS DADOS DO CLIMA
    clima = {
        "horario": horario_formatado,
        "temperatura": temperatura,
        "umidade": umidade,
        "vento": velocidade,
        "sensacao_termica": sensacao_termica,
        "probabilidade_chuva": probabilidade_chuva,
        "classificacao_chuva": classificacao_chuva
    }

    # CRIAÇÃO DO DATAFRAME
    df = pd.DataFrame([clima])

    # CAMINHO DO HISTÓRICO
    caminho_arquivo = os.path.join(
        os.path.dirname(__file__),
        "boletim_clima_corrigido.xlsx"
    )

    # SALVAMENTO E LEITURA DO HISTÓRICO
    if dados_reais:

        if os.path.exists(caminho_arquivo):
            historico = pd.read_excel(caminho_arquivo)
        else:
            historico = pd.DataFrame()

        historico = pd.concat(
            [historico, df],
            ignore_index=True
        )

        historico = historico.drop_duplicates(
            subset=["horario"],
            keep="last"
        )

        historico = historico.reindex(columns=df.columns)

        historico.to_excel(caminho_arquivo, index=False)

    else:

        if os.path.exists(caminho_arquivo):
            historico = pd.read_excel(caminho_arquivo)
        else:
            historico = pd.DataFrame(columns=df.columns)

    # DEVOLVE OS RESULTADOS PARA QUEM CHAMAR A FUNÇÃO
    return clima, historico


# EXECUÇÃO DIRETA PELO TERMINAL
if __name__ == "__main__":

    clima, historico = executar()

    exibir_clima(clima)
    exibir_estatisticas(historico)

 







