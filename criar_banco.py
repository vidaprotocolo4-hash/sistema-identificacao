import sqlite3

conn = sqlite3.connect("usuarios.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT,
matricula TEXT,
setor TEXT,
tipo_sanguineo TEXT,
alergias TEXT,
condicoes TEXT,
contato TEXT
)
""")

conn.commit()
conn.close()

print("Banco criado com sucesso!")