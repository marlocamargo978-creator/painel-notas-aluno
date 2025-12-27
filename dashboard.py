"""Criando um dashboard ao stilo power BI
"""
import streamlit as st
import pandas as pd

#1. Configuração da página
st.set_page_config(page_title="Painel do aluno", page_icon="")

#Titulo e subtitulo(Como se fosse um texto do Power BI)
st.title(" Painel de desempenho acadêmico")
st.write("Este é um dashboard interativo rodando 100% em python no linux")

#2. Dados
dados = {
    'Materia': ['Lógica', 'Banco de dados', 'Eng. de software', 'Python', 'Matematica'],
    'Nota': [8.5, 7.0, 9.2, 8.8, 6.5],
    'Carga horaria': [40, 60, 80, 40, 60]
}
df = pd.DataFrame(dados)

#3. Barra lateral(sidebar) - filtros
#No power BI, isso seria o painel de segmentaçao de dados.
st.sidebar.header("Filtros")
nota_minima = st.sidebar.slider("Filtrar por nota minima", 0.0, 10.0, 5.0)

#Aplicando o filtro 
df_filtrado = df[df['Nota'] >= nota_minima]

#4. Exibindo os dados(Kpis e tabela)
col1, col2 = st.columns(2) #Divide a tela em 2 colunas
col1.metric("Média geral", round(df_filtrado['Nota'].mean(), 2))
col2.metric("Matérias listadas", len(df_filtrado))

st.subheader("Tabela de detalhes")
st.dataframe(df_filtrado) #Mostra a tabela como a do excel

#5. Graficos interativos
st.subheader("Grafico de notas por materia")

#O streamlit cria o grafico de barras usando a coluna materia como indice
st.bar_chart(df_filtrado.set_index('Materia')['Nota'])

#Grafico de linha 
st.subheader("Comparativo de carga horaria")
st.line_chart(df_filtrado.set_index('Materia')['Carga horaria'])