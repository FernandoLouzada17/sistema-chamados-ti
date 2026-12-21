import streamlit as st
import database as db

# Configuração da página
st.set_page_config(page_title="Help Desk TI", page_icon="💻", layout="wide")

# Garante que o banco e a tabela existem
db.criar_tabela()

st.title("💻 Sistema de Chamados de TI (Help Desk)")

# Abas do sistema
aba1, aba2, aba3 = st.tabs(["➕ Abrir Chamado", "🛠️ Gerenciar Chamados", "📊 Dashboard"])

# --- ABA 1: ABRIR CHAMADO ---
with aba1:
    st.subheader("Novo Ticket de Suporte")
    with st.form("form_chamado", clear_on_submit=True):
        col1, col2 = st.columns(2)
        titulo = col1.text_input("Título do Problema", placeholder="Ex: Erro ao acessar ERP")
        solicitante = col2.text_input("Solicitante", placeholder="Ex: Maria Silva")
        
        col3, col4 = st.columns(2)
        setor = col3.selectbox("Setor", ["Logística", "Financeiro", "RH", "Comercial", "TI", "Operações"])
        prioridade = col4.selectbox("Prioridade", ["Baixa", "Média", "Alta", "Crítica"])
        
        descricao = st.text_area("Descrição detalhada", placeholder="Descreva o erro ou solicitação...")
        
        enviado = st.form_submit_button("Registrar Chamado", type="primary")
        
        if enviado:
            if titulo and solicitante and descricao:
                db.inserir_chamado(titulo, solicitante, setor, prioridade, descricao)
                st.success("Chamado registrado com sucesso!")
            else:
                st.warning("Preencha o título, o solicitante e a descrição.")

# --- ABA 2: GERENCIAR CHAMADOS ---
with aba2:
    st.subheader("Fila de Atendimento")
    df = db.listar_chamados()
    
    if df.empty:
        st.info("Nenhum chamado cadastrado ainda. Abra um na primeira aba!")
    else:
        # Filtros
        col_f1, col_f2 = st.columns(2)
        filtro_status = col_f1.multiselect("Filtrar por Status", ["Aberto", "Em andamento", "Resolvido"], default=["Aberto", "Em andamento", "Resolvido"])
        filtro_prioridade = col_f2.multiselect("Filtrar por Prioridade", ["Baixa", "Média", "Alta", "Crítica"], default=["Baixa", "Média", "Alta", "Crítica"])
        
        df_filtrado = df[(df["status"].isin(filtro_status)) & (df["prioridade"].isin(filtro_prioridade))]
        st.dataframe(df_filtrado, use_container_width=True, hide_index=True)
        
        st.divider()
        st.subheader("Atualizar ou Excluir Chamado")
        col_a1, col_a2, col_a3 = st.columns([1, 2, 1])
        
        id_selecionado = col_a1.selectbox("ID do Chamado", df["id"].tolist())
        novo_status = col_a2.selectbox("Novo Status", ["Aberto", "Em andamento", "Resolvido"])
        
        if col_a3.button("Atualizar Status", use_container_width=True):
            db.atualizar_status(id_selecionado, novo_status)
            st.success(f"Chamado #{id_selecionado} atualizado para '{novo_status}'!")
            st.rerun()
            
        if st.button("🗑️ Excluir Chamado Selecionado"):
            db.excluir_chamado(id_selecionado)
            st.warning(f"Chamado #{id_selecionado} excluído.")
            st.rerun()

# --- ABA 3: DASHBOARD ---
with aba3:
    st.subheader("Indicadores de Atendimento")
    df = db.listar_chamados()
    
    if df.empty:
        st.info("Cadastre alguns chamados para visualizar os gráficos.")
    else:
        total = len(df)
        abertos = len(df[df["status"] == "Aberto"])
        andamento = len(df[df["status"] == "Em andamento"])
        resolvidos = len(df[df["status"] == "Resolvido"])
        
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Total de Chamados", total)
        k2.metric("Abertos", abertos)
        k3.metric("Em Andamento", andamento)
        k4.metric("Resolvidos", resolvidos)
        
        st.divider()
        g1, g2 = st.columns(2)
        with g1:
            st.write("**Chamados por Setor**")
            st.bar_chart(df["setor"].value_counts())
        with g2:
            st.write("**Chamados por Prioridade**")
            st.bar_chart(df["prioridade"].value_counts())