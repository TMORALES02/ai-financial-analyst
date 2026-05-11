import streamlit as st
import pandas as pd
from financial_analyzer import (
    obtener_noticias,
    construir_texto_noticias,
    generar_analisis,
    extraer_score,
    detectar_sentimiento
)


st.title("AI Financial Analyst")
ticker = st.text_input(
    "Ingresa un ticker (ej: AAPL, NVDA, TSLA)"
)
if ticker:

    noticias = obtener_noticias(ticker)

    for noticia in noticias[:5]:

        st.subheader(noticia["headline"])

        st.write(noticia["summary"])

        st.write(noticia["url"])

        st.divider()
    
    texto_noticias = construir_texto_noticias(noticias)
    
    
    try:

        with st.spinner("Analizando noticias financieras..."):

            analisis = generar_analisis(ticker, texto_noticias)

        st.header("Análisis IA")
        st.write(analisis)

        score = extraer_score(analisis)
        sentimiento = detectar_sentimiento(analisis)

        if score:
            st.metric("Sentiment Score", score)
            grafico_data = pd.DataFrame(
            {
             "Ticker": [ticker],
             "Sentiment Score": [score]
            }
            )

            st.bar_chart(
            grafico_data.set_index("Ticker")
            )

        if sentimiento == "Bullish":
            st.success("🟢 Sentimiento Bullish")

        elif sentimiento == "Bearish":
            st.error("🔴 Sentimiento Bearish")

        elif sentimiento == "Neutral":
            st.warning("🟡 Sentimiento Neutral")

    except Exception as e:

        st.error("Ocurrió un error al generar el análisis.")
        st.exception(e)