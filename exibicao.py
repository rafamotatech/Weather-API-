def exibir_clima(clima):
    print("=========== BOLETIM METEOROLÓGICO ===========")
    
    if clima ["horario"] is not None:
     print(f"Horário: {clima['horario']}")
    else:
     print('O Horario nao esta disponivel no momento!')
    if clima['vento'] is not None:
     print(f"Velocidade do vento: {clima['vento']} km/h")
    else:
     print('A velocidade não esta disponivel no momento!')
    if clima["temperatura"] is not None:
     print(f"Temperatura: {clima['temperatura']} °C")
    else:
     print('Temperatura indisponivel no momento!')
    if clima["umidade"] is not None: 
     print(f"Umidade: {clima['umidade']} %")
    else:
     print('A umidade não esta disponivel no momento!')
    if clima["sensacao_termica"] is not None:
     print(f"Sensação térmica: {clima['sensacao_termica']} °C")
    else:
     print('A sensaçao termica não esta disponivel no momento!')

    if clima["classificacao_chuva"] is not None:
     print(f"Classificação da chuva: {clima['classificacao_chuva']}")

    else:
     print('A classificação não esta disponivel no momento!')
    
    print('=================================================')

def exibir_estatisticas(historico):
    if historico.empty:
     print("Ainda não existem registros meteorológicos.")
     return
    print("=========== ESTATÍSTICAS METEOROLÓGICAS ===========")
    temperatura_media = historico["temperatura"].mean()
    print(f"Temperatura média: {temperatura_media:.2f} °C")
    temperatura_maxima = historico["temperatura"].max()
    print(f"Maior temperatura: {temperatura_maxima:.2f} °C")
    temperatura_minima = historico["temperatura"].min()
    print(f"Menor temperatura: {temperatura_minima:.2f} °C")

    umidade_media = historico["umidade"].mean()
    print(f'Umidade média: {umidade_media:.2f} % ')
    umidade_maxima = historico["umidade"].max()
    print(f'Umidade máxima: {umidade_maxima:.2f} %')
    umidade_minima = historico["umidade"].min()
    print(f'Umidade mínima: {umidade_minima:.2f} %')

    velocidade_media = historico["vento"].mean()
    print(f'Velocidade média do vento : {velocidade_media:.2f} km/h')
    velocidade_maxima = historico["vento"].max()
    print(f'Velocidade máxima do vento: {velocidade_maxima:.2f} km/h')
    velocidade_minima = historico["vento"].min()
    print(f'Velocidade mínima do vento: {velocidade_minima:.2f} km/h')

    sensacao_termica_media =  historico["sensacao_termica"].mean()
    print(f'Sensação termica média: {sensacao_termica_media:.2f} °C')
    sensacao_termica_maxima = historico["sensacao_termica"].max()
    print(f'Sensação termica máxima : {sensacao_termica_maxima:.2f} °C')
    sensacao_termica_minima = historico["sensacao_termica"].min()
    print(f'Sensação termica mínima: {sensacao_termica_minima:.2f} °C')


    total_registros = historico["temperatura"].count()
    print(f"Total de registros meteorológicos: {total_registros}")
    print("===================================================")


import pandas as pd 



def calcular_estatisticas(historico):
    if historico.empty:
      return{
        "media_temperatura":None,
        "max_temperatura":None,
        "min_temperatura":None,
        "total_registros":0
      }


    media = historico["temperatura"].mean()
    maxima = historico["temperatura"].max()
    minima = historico["temperatura"].min()

    return{
       "media_temperatura": round(float(media), 2) if pd.notna(media) else None,
        "max_temperatura": round(float(maxima), 2) if pd.notna(maxima) else None,
        "min_temperatura": round(float(minima), 2) if pd.notna(minima) else None,
        "total_registros": int(historico["temperatura"].count())
    }