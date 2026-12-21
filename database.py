import sqlite3
from datetime import datetime
import pandas as pd

DB_NAME = "chamados.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chamados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            solicitante TEXT NOT NULL,
            setor TEXT NOT NULL,
            prioridade TEXT NOT NULL,
            descricao TEXT NOT NULL,
            status TEXT NOT NULL,
            data_abertura TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def inserir_chamado(titulo, solicitante, setor, prioridade, descricao):
    conn = conectar()
    cursor = conn.cursor()
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
    cursor.execute("""
        INSERT INTO chamados (titulo, solicitante, setor, prioridade, descricao, status, data_abertura)
        VALUES (?, ?, ?, ?, ?, 'Aberto', ?)
    """, (titulo, solicitante, setor, prioridade, descricao, data_atual))
    conn.commit()
    conn.close()

def listar_chamados():
    conn = conectar()
    df = pd.read_sql_query("SELECT * FROM chamados ORDER BY id DESC", conn)
    conn.close()
    return df

def atualizar_status(id_chamado, novo_status):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE chamados SET status = ? WHERE id = ?", (novo_status, id_chamado))
    conn.commit()
    conn.close()

def excluir_chamado(id_chamado):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM chamados WHERE id = ?", (id_chamado,))
    conn.commit()
    conn.close()