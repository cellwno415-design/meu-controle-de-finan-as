import streamlit as st
import pandas as pd
import os

# Configuração da página
st.set_page_config(page_title="Meu Controle Financeiro", layout="centered")

st.title("💰 Meu Controle Financeiro")

ARQUIVO = "dados_financeiros.xlsx"

# Função para carregar dados
def carregar_dados():
    if os.path.exists(ARQUIVO):
        return pd.read_excel(ARQUIVO)
    return pd.DataFrame(columns=['Data', 'Descrição', 'Categoria', 'Valor'])

# Interface de entrada
with st.form("nova_transacao", clear_on_submit=True):
    col1, col2 = st.columns(2)
    data = col1.date_input("Data")
    valor = col2.number_input("Valor (Negativo para gastos)", step=0.01)
    desc = st.text_input("Descrição (Ex: Salário, Aluguel)")
    cat = st.selectbox("Categoria", ["Renda", "Moradia", "Alimentação", "Transporte", "Lazer", "Outros"])
    
    botao = st.form_submit_button("Salvar Registro")

if botao:
    df = carregar_dados()
    nova_linha = pd.DataFrame([[data, desc, cat, valor]], columns=df.columns)
    df = pd.concat([df, nova_linha], ignore_index=True)
    df.to_excel(ARQUIVO, index=False)
    st.success("Registrado com sucesso!")

# Exibição dos resultados
df_atual = carregar_dados()
if not df_atual.empty:
    st.divider()
    saldo = df_atual['Valor'].sum()
    st.metric("Saldo Atual", f"R$ {saldo:.2f}")
    
    st.subheader("Histórico de Lançamentos")
    st.dataframe(df_atual.sort_index(ascending=False), use_container_width=True)
    
    if st.button("Limpar Tudo"):
        if os.path.exists(ARQUIVO):
            os.remove(ARQUIVO)
            st.rerun()
