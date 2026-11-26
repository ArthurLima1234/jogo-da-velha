# 06b. Mao na Massa (Parte 2): Infraestrutura, UI e Main

Com o dominio isolado e testado na [Parte 1](./06-mao-na-massa-jogo-da-velha.md), vamos construir a camada de banco de dados (SQLite), a interface Tkinter desacoplada e o ponto de entrada `main.py`.

---

## Etapa 5: Criar a Camada de Infraestrutura em `src/infra/repositorio_placar.py`

Mova toda a responsabilidade de SQLite para `src/infra/repositorio_placar.py`:

```python
from pathlib import Path
import sqlite3

from src.dominio.modelos import Placar


class RepositorioPlacar:
    """Gerencia a persistencia do placar em banco de dados SQLite."""

    def __init__(self, caminho_db: Path) -> None:
        self.caminho_db = caminho_db

    def _conectar(self) -> sqlite3.Connection:
        return sqlite3.connect(self.caminho_db)

    def inicializar(self) -> None:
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

    def carregar(self) -> Placar:
        with self._conectar() as conn:
            registro = conn.execute(
                "SELECT vitorias_x, vitorias_o, empates FROM placar WHERE id = 1"
            ).fetchone()

        if not registro:
            return Placar()

        return Placar(
            vitorias_x=registro[0],
            vitorias_o=registro[1],
            empates=registro[2],
        )

    def salvar(self, placar: Placar) -> None:
        with self._conectar() as conn:
            conn.execute(
                """
                UPDATE placar
                SET vitorias_x = ?, vitorias_o = ?, empates = ?
                WHERE id = 1
                """,
                (placar.vitorias_x, placar.vitorias_o, placar.empates),
            )
```

Valide e commite:
```bash
python -m py_compile src/infra/repositorio_placar.py
git add src/infra/repositorio_placar.py
git commit -m "feat: cria repositorio sqlite para persistencia do placar"
```

---

## Etapa 6: Criar a Camada de Interface em `src/ui/janela_jogo.py`

Crie `src/ui/janela_jogo.py` recebendo `jogo` e `repositorio` por injecao de dependencia. Ela cuida apenas de widgets, cores e mensagens na tela:

```python
import tkinter as tk
from tkinter import messagebox

from src.dominio.jogo import JOGADOR_X, TAMANHO_TABULEIRO, JogoDaVelha
from src.dominio.modelos import Placar, ResultadoJogada
from src.infra.repositorio_placar import RepositorioPlacar

COR_X = "blue"
COR_O = "red"
COR_PADRAO = "black"


class JanelaJogo:
    """Interface grafica Tkinter para o Jogo da Velha."""

    def __init__(
        self,
        root: tk.Tk,
        jogo: JogoDaVelha,
        repositorio: RepositorioPlacar,
    ) -> None:
        self.root = root
        self.jogo = jogo
        self.repositorio = repositorio
        self.placar: Placar = self.repositorio.carregar()
        self.root.title("Jogo da Velha")
        self.root.resizable(False, False)
        self.botoes: list[list[tk.Button | None]] = [
            [None for _ in range(TAMANHO_TABULEIRO)]
            for _ in range(TAMANHO_TABULEIRO)
        ]
        self._criar_tabuleiro()
        self._criar_placar_ui()
        self._criar_controles_ui()
        self._atualizar_placar_ui()

    def _criar_tabuleiro(self) -> None:
        for linha in range(TAMANHO_TABULEIRO):
            for coluna in range(TAMANHO_TABULEIRO):
                botao = tk.Button(
                    self.root,
                    text="",
                    width=10,
                    height=6,
                    command=lambda lin=linha, col=coluna: self._ao_clicar_casa(lin, col),
                )
                botao.grid(row=linha, column=coluna, padx=5, pady=5)
                self.botoes[linha][coluna] = botao

    def _criar_placar_ui(self) -> None:
        self.rotulo_placar = tk.Label(self.root, text="", font=("Arial", 11, "bold"))
        self.rotulo_placar.grid(
            row=TAMANHO_TABULEIRO,
            column=0,
            columnspan=TAMANHO_TABULEIRO,
            pady=(4, 4),
        )

    def _criar_controles_ui(self) -> None:
        self.botao_zerar = tk.Button(
            self.root,
            text="Zerar Placar",
            command=self._ao_zerar_placar,
        )
        self.botao_zerar.grid(
            row=TAMANHO_TABULEIRO + 1,
            column=0,
            columnspan=TAMANHO_TABULEIRO,
            pady=(0, 8),
        )

    def _atualizar_placar_ui(self) -> None:
        texto = (
            f"X: {self.placar.vitorias_x}  |  "
            f"Empates: {self.placar.empates}  |  "
            f"O: {self.placar.vitorias_o}"
        )
        self.rotulo_placar.config(text=texto)

    def _ao_clicar_casa(self, linha: int, coluna: int) -> None:
        jogador_da_jogada = self.jogo.turno_atual
        resultado = self.jogo.fazer_jogada(linha, coluna)
        if resultado == ResultadoJogada.INVALIDA:
            return

        self._marcar_botao(linha, coluna, jogador_da_jogada)
        if resultado == ResultadoJogada.VITORIA:
            self.placar.registrar_vitoria(jogador_da_jogada)
            self._finalizar_rodada(f"O jogador {jogador_da_jogada} venceu!")
        elif resultado == ResultadoJogada.EMPATE:
            self.placar.registrar_empate()
            self._finalizar_rodada("Deu velha! Empate!")

    def _marcar_botao(self, linha: int, coluna: int, jogador: str) -> None:
        botao = self.botoes[linha][coluna]
        if botao is None:
            return
        cor = COR_X if jogador == JOGADOR_X else COR_O
        botao.config(text=jogador, fg=cor)

    def _finalizar_rodada(self, mensagem: str) -> None:
        self.repositorio.salvar(self.placar)
        self._atualizar_placar_ui()
        messagebox.showinfo("Fim de Jogo", mensagem)
        self._reiniciar_partida()

    def _ao_zerar_placar(self) -> None:
        self.placar.zerar()
        self.repositorio.salvar(self.placar)
        self._atualizar_placar_ui()
        self._reiniciar_partida()

    def _reiniciar_partida(self) -> None:
        self.jogo.reiniciar()
        for linha in range(TAMANHO_TABULEIRO):
            for coluna in range(TAMANHO_TABULEIRO):
                botao = self.botoes[linha][coluna]
                if botao is not None:
                    botao.config(text="", fg=COR_PADRAO)
```

Valide e commite:
```bash
python -m py_compile src/ui/janela_jogo.py
git add src/ui/janela_jogo.py
git commit -m "feat: separa interface grafica tkinter na camada de ui"
```

---

## Etapa 7: Conectar Tudo no `main.py` e Limpar o Arquivo Antigo

Crie `main.py` na raiz do projeto com o codigo de montagem mostrado na Secao 3 do [Modulo 05](./05-arquitetura-dependencias-e-imports.md).

Agora teste tudo antes de remover o `velha.py` antigo:
```bash
python -m unittest discover -s tests -v
python main.py
```

Depois de jogar uma partida e confirmar que o placar continuou salvo ao reabrir `python main.py`, remova o `velha.py` antigo e finalize o commit:
```bash
git rm velha.py
git add main.py
git commit -m "refactor: conecta camadas no main e remove arquivo monolitico"
git log --oneline -n 10
```

Parabens! Voce acabou de sair de um arquivo monolitico sem testes para uma arquitetura profissional com 7 commits limpos. Agora confira o [Modulo 07 - Padrao Universal de Trabalho](./07-padrao-universal-de-trabalho.md).
