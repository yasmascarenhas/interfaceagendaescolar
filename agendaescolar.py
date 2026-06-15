import customtkinter as ctk
from tkinter import messagebox
import sqlite3


# Configuração da aparência
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


# Janela principal
app = ctk.CTk()
app.title("Agenda Escolar - Desenvolvimento de Sistemas")
app.geometry("800x600")
app.configure(fg_color="#0A0A0D")


# Banco de dados
conn = sqlite3.connect("agenda.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS agenda (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT,
    professor TEXT,
    turma TEXT,
    disciplina TEXT,
    atividade TEXT
)
""")


conn.commit()


# Título
titulo = ctk.CTkLabel(
    app,
    text="Agenda Escolar - Colégio Vespasiano",
    font=("Arial", 24, "bold"),
    text_color="#FF3FA4"
)
titulo.pack(pady=20)


# Frame principal
frame = ctk.CTkFrame(
    app,
    fg_color="#141418",
    border_width=2,
    border_color="#FF3FA4"
)
frame.pack(fill="both", expand=True, padx=20, pady=20)


# DATA
ctk.CTkLabel(frame, text="Data:", text_color="#FF3FA4").pack(anchor="w", padx=10, pady=(10, 0))
entry_data = ctk.CTkEntry(
    frame,
    width=300,
    fg_color="#0F0F14",
    border_color="#FF3FA4",
    border_width=2,
    text_color="#FFFFFF"
)
entry_data.pack(padx=10, pady=5)


# PROFESSOR
ctk.CTkLabel(frame, text="Professor(a):", text_color="#FF3FA4").pack(anchor="w", padx=10)
entry_prof = ctk.CTkEntry(
    frame,
    width=300,
    fg_color="#0F0F14",
    border_color="#FF3FA4",
    border_width=2,
    text_color="#FFFFFF"
)
entry_prof.pack(padx=10, pady=5)


# TURMA
ctk.CTkLabel(frame, text="Turma:", text_color="#FF3FA4").pack(anchor="w", padx=10)
entry_turma = ctk.CTkEntry(
    frame,
    width=300,
    fg_color="#0F0F14",
    border_color="#FF3FA4",
    border_width=2,
    text_color="#FFFFFF"
)
entry_turma.pack(padx=10, pady=5)


# DISCIPLINA
ctk.CTkLabel(frame, text="Disciplina:", text_color="#FF3FA4").pack(anchor="w", padx=10)
entry_disciplina = ctk.CTkEntry(
    frame,
    width=300,
    fg_color="#0F0F14",
    border_color="#FF3FA4",
    border_width=2,
    text_color="#FFFFFF"
)
entry_disciplina.pack(padx=10, pady=5)


# ATIVIDADES
ctk.CTkLabel(frame, text="Atividades / Conteúdo da Aula:", text_color="#FF3FA4").pack(anchor="w", padx=10)


texto_atividades = ctk.CTkTextbox(
    frame,
    width=700,
    height=150,
    fg_color="#0F0F14",
    text_color="#FFFFFF",
    border_color="#FF3FA4",
    border_width=2
)
texto_atividades.pack(padx=10, pady=10)


#LISTA MENOR
lista = ctk.CTkTextbox(
    frame,
    width=700,
    height=90,
    fg_color="#0F0F14",
    text_color="#FFFFFF",
    border_color="#FF3FA4",
    border_width=2
)
lista.pack(padx=10, pady=5)


# FUNÇÃO SALVAR
def salvar():
    data = entry_data.get()
    professor = entry_prof.get()
    turma = entry_turma.get()
    disciplina = entry_disciplina.get()
    atividade = texto_atividades.get("1.0", "end").strip()


    if not data or not professor or not turma or not disciplina or not atividade:
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return


    cursor.execute("""
        INSERT INTO agenda (data, professor, turma, disciplina, atividade)
        VALUES (?, ?, ?, ?, ?)
    """, (data, professor, turma, disciplina, atividade))


    conn.commit()


    registro = (
        f"\nData: {data}\n"
        f"Professor(a): {professor}\n"
        f"Turma: {turma}\n"
        f"Disciplina: {disciplina}\n"
        f"Atividade: {atividade}\n"
        f"{'-'*50}\n"
    )


    lista.insert("end", registro)


    messagebox.showinfo("Sucesso", "Salvo no banco de dados!")
    limpar()


# FUNÇÃO LIMPAR
def limpar():
    entry_data.delete(0, "end")
    entry_prof.delete(0, "end")
    entry_turma.delete(0, "end")
    entry_disciplina.delete(0, "end")
    texto_atividades.delete("1.0", "end")


# CARREGAR DADOS DO BANCO AO ABRIR
def carregar_dados():
    cursor.execute("""
        SELECT data, professor, turma, disciplina, atividade FROM agenda
    """)
    registros = cursor.fetchall()


    for r in registros:
        registro = (
            f"\nData: {r[0]}\n"
            f"Professor(a): {r[1]}\n"
            f"Turma: {r[2]}\n"
            f"Disciplina: {r[3]}\n"
            f"Atividade: {r[4]}\n"
            f"{'-'*50}\n"
        )
        lista.insert("end", registro)


# FECHAR APP
def fechar():
    conn.close()
    app.destroy()


app.protocol("WM_DELETE_WINDOW", fechar)


# BOTÕES CENTRALIZADOS
frame_botoes = ctk.CTkFrame(frame, fg_color="transparent")
frame_botoes.pack(pady=10, fill="x")


frame_botoes.grid_columnconfigure(0, weight=1)
frame_botoes.grid_columnconfigure(3, weight=1)


btn_salvar = ctk.CTkButton(
    frame_botoes,
    text="Salvar",
    command=salvar,
    width=150,
    fg_color="#3F99FF",
    hover_color="#3778C2"
)
btn_salvar.grid(row=0, column=1, padx=10)


btn_limpar = ctk.CTkButton(
    frame_botoes,
    text="Limpar",
    command=limpar,
    width=150,
    fg_color="#69CB4E",
    hover_color="#5BC451"
)
btn_limpar.grid(row=0, column=2, padx=10)


# Quando rodar o sistema vai carregar os dados
carregar_dados()


app.mainloop()

