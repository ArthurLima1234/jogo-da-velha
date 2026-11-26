import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
class JogoDaVelha:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Velha")
        self.root.resizable(False, False)
        self.turno = "X"
        self.botoes = [[None for _ in range(3)] for _ in range(3)]
        self.caminho_db = Path(__file__).resolve().parent / "placar.db"
        self.inicializar_banco()
        self.placar = self.carregar_placar()
        self.criar_tabuleiro()
        self.criar_placar_ui()
        self.criar_controles_ui()
        self.atualizar_placar_ui()
    def _conectar(self):
        return sqlite3.connect(self.caminho_db)
    def inicializar_banco(self):
        with self._conectar() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS placar (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    vitorias_x INTEGER NOT NULL DEFAULT 0,
                    vitorias_o INTEGER NOT NULL DEFAULT 0,
                    empates INTEGER NOT NULL DEFAULT 0
                )
                """
            )
            conn.execute(
                """
                INSERT OR IGNORE INTO placar (id, vitorias_x, vitorias_o, empates)
                VALUES (1, 0, 0, 0)
                """
            )
    def carregar_placar(self):
        with self._conectar() as conn:
            row = conn.execute(
                "SELECT vitorias_x, vitorias_o, empates FROM placar WHERE id = 1"
            ).fetchone()
        if not row:
            return {"X": 0, "O": 0, "E": 0}
        return {"X": row[0], "O": row[1], "E": row[2]}
    def salvar_placar(self):
        with self._conectar() as conn:
            conn.execute(
                """
                UPDATE placar
                SET vitorias_x = ?, vitorias_o = ?, empates = ?
                WHERE id = 1
                """,
                (self.placar["X"], self.placar["O"], self.placar["E"]),
            )
    def criar_tabuleiro(self):
        for linha in range(3):
            for coluna in range(3):
                btn = tk.Button(
                    self.root,
                    text="",
                    width=10,
                    height=6,
                    command=lambda r=linha, c=coluna: self.clicar(r, c),
                )
                btn.grid(row=linha, column=coluna, padx=5, pady=5)
                self.botoes[linha][coluna] = btn
    def criar_placar_ui(self):
        self.lbl_placar = tk.Label(self.root, text="", font=("Arial", 11, "bold"))
        self.lbl_placar.grid(row=3, column=0, columnspan=3, pady=(4, 4))
    def criar_controles_ui(self):
        self.btn_zerar = tk.Button(
            self.root,
            text="Zerar Placar",
            command=self.zerar_placar,
        )
        self.btn_zerar.grid(row=4, column=0, columnspan=3, pady=(0, 8))
    def atualizar_placar_ui(self):
        self.lbl_placar.config(
            text=f"X: {self.placar['X']}  |  Empates: {self.placar['E']}  |  O: {self.placar['O']}"
        )
    def zerar_placar(self):
        self.placar = {"X": 0, "O": 0, "E": 0}
        self.salvar_placar()
        self.atualizar_placar_ui()
        self.reiniciar()
    def clicar(self, linha, coluna):
        if self.botoes[linha][coluna]["text"] == "":
            jogador_atual = self.turno
            self.botoes[linha][coluna]["text"] = jogador_atual
            self.botoes[linha][coluna]["fg"] = "blue" if jogador_atual == "X" else "red"
            if self.checar_vitoria():
                self.placar[jogador_atual] += 1
                self.salvar_placar()
                self.atualizar_placar_ui()
                messagebox.showinfo("Fim de Jogo", f"O jogador {jogador_atual} venceu!")
                self.reiniciar()
            elif self.checar_empate():
                self.placar["E"] += 1
                self.salvar_placar()
                self.atualizar_placar_ui()
                messagebox.showinfo("Fim de Jogo", "Deu velha! Empate!")
                self.reiniciar()
            else:
                self.turno = "O" if self.turno == "X" else "X"
    def checar_vitoria(self):
        for i in range(3):
            if (
                self.botoes[i][0]["text"]
                == self.botoes[i][1]["text"]
                == self.botoes[i][2]["text"]
                != ""
            ):
                return True
            if (
                self.botoes[0][i]["text"]
                == self.botoes[1][i]["text"]
                == self.botoes[2][i]["text"]
                != ""
            ):
                return True
        if (
            self.botoes[0][0]["text"]
            == self.botoes[1][1]["text"]
            == self.botoes[2][2]["text"]
            != ""
        ):
            return True
        if (
            self.botoes[0][2]["text"]
            == self.botoes[1][1]["text"]
            == self.botoes[2][0]["text"]
            != ""
        ):
            return True
        return False
    def checar_empate(self):
        for linha in range(3):
            for coluna in range(3):
                if self.botoes[linha][coluna]["text"] == "":
                    return  False
        return True
    def reiniciar(self):
        self.turno = "X"
        for linha in range(3):
            for coluna in range(3):
                self.botoes[linha][coluna]["text"] = ""
                self.botoes[linha][coluna]["fg"] = "black"
if __name__ == "__main__":
    root = tk.Tk()
    app = JogoDaVelha(root)
    root.mainloop()