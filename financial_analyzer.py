import requests
import os
from config import (
    MODEL_NAME,
    NEWS_LIMIT,
    START_DATE,
    END_DATE
)
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")

client = OpenAI()




def obtener_noticias(ticker):

    url = (
        f"https://finnhub.io/api/v1/company-news"
        f"?symbol={ticker}"
        f"&from={START_DATE}"
        f"&to={END_DATE}"
        f"&token={FINNHUB_API_KEY}"
    )

    response = requests.get(url)
    noticias = response.json()
    return noticias


def construir_texto_noticias(noticias):

    texto_noticias = ""

    for noticia in noticias[:NEWS_LIMIT]:

        texto_noticias += (
            f"Título: {noticia['headline']}\n"
            f"Resumen: {noticia['summary']}\n\n"
        )
    return texto_noticias



def generar_analisis(ticker, texto_noticias):
    prompt = f"""
    Actúa como un analista financiero profesional.

    Analiza las siguientes noticias financieras sobre la empresa {ticker}.

    Responde EXACTAMENTE con este formato:

    Resumen General:
    ...

    Sentimiento:
    (Bullish, Bearish o Neutral)

    Sentiment Score:
    (un número del 1 al 10 donde 1 es muy bearish y 10 muy bullish)

    Riesgos:
    - riesgo 1
    - riesgo 2

    Oportunidades:
    - oportunidad 1
    - oportunidad 2

    Conclusión:
    ...

    Noticias:
    {texto_noticias}
    """
    response = client.responses.create(
            model=MODEL_NAME,
            input=prompt
            )

    analisis = response.output[0].content[0].text

    return analisis



def extraer_score(analisis):

    lineas = analisis.split("\n")

    for i, line in enumerate(lineas):

        if "Sentiment Score" in line:

            # Buscar la siguiente línea con el número
            if i + 1 < len(lineas):

                score_texto = lineas[i + 1].strip()

                # Caso "8/10"
                if "/" in score_texto:

                    score_numero = score_texto.split("/")[0]

                    return float(score_numero)

                # Caso "8"
                return float(score_texto)

    return None

def detectar_sentimiento(analisis):
    
    if "Bullish" in analisis:
        return "Bullish"

    elif "Bearish" in analisis:
        return "Bearish"

    elif "Neutral" in analisis:
        return "Neutral"

    return None