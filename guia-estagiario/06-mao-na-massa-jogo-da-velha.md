# 06. Mao na Massa (Parte 1): Dominio e Testes

Agora voce vai aplicar tudo o que estudou nos modulos 01 a 05 no projeto real. A regra aqui e trabalhar em **fatias pequenas**: criar uma parte, validar no terminal e fazer um commit limpo antes de passar para a proxima.

Nesta Parte 1 faremos as Etapas 1 a 4 (Git, estrutura de pastas, modelos, regras puras e testes). Na [Parte 2](./06b-mao-na-massa-infra-e-ui.md) faremos o SQLite, a janela Tkinter e o `main.py`.

> **Importante:** Rode todos os comandos a partir da pasta raiz do repositorio (`jogo-da-velha`).

---

## Etapa 1: Proteger o Repositorio com `.gitignore` e Branch

Se voce ainda nao fez o exercicio do Modulo 01, execute agora:

```bash
git switch -c refactor/arquitetura-em-camadas
```

Crie o arquivo `.gitignore` na raiz com o conteudo ensinado no [Modulo 01](./01-tutorial-git.md) (ignorando `placar.db`, `*.db`, `__pycache__/`, `.venv/`, `.env`, `.vscode/`).

Valide e commite:
```bash
git status
git add .gitignore
git commit -m "chore: adiciona gitignore para banco local e cache python"
```

---

## Etapa 2: Criar a Estrutura de Pastas e os Modelos do Dominio

Crie as pastas e os arquivos vazios `__init__.py` dentro de cada pacote:
- `src/__init__.py`
- `src/dominio/__init__.py`
- `src/infra/__init__.py`
- `src/ui/__init__.py`
- `tests/__init__.py`

Agora crie `src/dominio/modelos.py`:

```python
from dataclasses import dataclass
from enum import Enum


class ResultadoJogada(Enum):
    """Representa o desfecho possivel de uma tentativa de jogada."""

    CONTINUA = "continua"
    VITORIA = "vitoria"
    EMPATE = "empate"
    INVALIDA = "invalida"


@dataclass
class Placar:
    """Agrupa a pontuacao acumulada das partidas."""

    vitorias_x: int = 0
    vitorias_o: int = 0
    empates: int = 0

    def registrar_vitoria(self, jogador: str) -> None:
        if jogador == "X":
            self.vitorias_x += 1
        elif jogador == "O":
            self.vitorias_o += 1

    def registrar_empate(self) -> None:
        self.empates += 1

    def zerar(self) -> None:
        self.vitorias_x = 0
        self.vitorias_o = 0
        self.empates = 0
```

Valide a sintaxe no terminal e commite:
```bash
python -m py_compile src/dominio/modelos.py
git add src/__init__.py src/dominio/__init__.py src/infra/__init__.py src/ui/__init__.py tests/__init__.py src/dominio/modelos.py
git commit -m "feat: cria estrutura de pacotes e modelos Placar e ResultadoJogada"
```

---

## Etapa 3: Isolar as Regras Puras em `src/dominio/jogo.py`

Crie `src/dominio/jogo.py` sem importar `tkinter` nem `sqlite3`:

```python
from src.dominio.modelos import ResultadoJogada

TAMANHO_TABULEIRO = 3
JOGADOR_X = "X"
JOGADOR_O = "O"
CASA_VAZIA = ""

COMBINACOES_VITORIA = (
    ((0, 0), (0, 1), (0, 2)),
    ((1, 0), (1, 1), (1, 2)),
    ((2, 0), (2, 1), (2, 2)),
    ((0, 0), (1, 0), (2, 0)),
    ((0, 1), (1, 1), (2, 1)),
    ((0, 2), (1, 2), (2, 2)),
    ((0, 0), (1, 1), (2, 2)),
    ((0, 2), (1, 1), (2, 0)),
)


class JogoDaVelha:
    """Controla o estado e as regras de uma partida de Jogo da Velha."""

    def __init__(self) -> None:
        self.turno_atual: str = JOGADOR_X
        self.tabuleiro: list[list[str]] = self._criar_tabuleiro_vazio()

    def fazer_jogada(self, linha: int, coluna: int) -> ResultadoJogada:
        if not self._posicao_valida(linha, coluna):
            return ResultadoJogada.INVALIDA

        if self.tabuleiro[linha][coluna] != CASA_VAZIA:
            return ResultadoJogada.INVALIDA

        self.tabuleiro[linha][coluna] = self.turno_atual

        if self.verificar_vitoria():
            return ResultadoJogada.VITORIA

        if self.verificar_empate():
            return ResultadoJogada.EMPATE

        self._alternar_turno()
        return ResultadoJogada.CONTINUA

    def verificar_vitoria(self) -> bool:
        for pos1, pos2, pos3 in COMBINACOES_VITORIA:
            simbolo = self.tabuleiro[pos1[0]][pos1[1]]
            if simbolo == CASA_VAZIA:
                continue
            if (
                simbolo == self.tabuleiro[pos2[0]][pos2[1]]
                and simbolo == self.tabuleiro[pos3[0]][pos3[1]]
            ):
                return True
        return False

    def verificar_empate(self) -> bool:
        return all(
            casa != CASA_VAZIA
            for linha in self.tabuleiro
            for casa in linha
        )

    def reiniciar(self) -> None:
        self.turno_atual = JOGADOR_X
        self.tabuleiro = self._criar_tabuleiro_vazio()

    def _alternar_turno(self) -> None:
        self.turno_atual = JOGADOR_O if self.turno_atual == JOGADOR_X else JOGADOR_X

    def _posicao_valida(self, linha: int, coluna: int) -> bool:
        return 0 <= linha < TAMANHO_TABULEIRO and 0 <= coluna < TAMANHO_TABULEIRO

    def _criar_tabuleiro_vazio(self) -> list[list[str]]:
        return [
            [CASA_VAZIA for _ in range(TAMANHO_TABULEIRO)]
            for _ in range(TAMANHO_TABULEIRO)
        ]
```

Valide e commite:
```bash
python -m py_compile src/dominio/jogo.py
git add src/dominio/jogo.py
git commit -m "feat: isola regras do jogo da velha na camada de dominio"
```

---

## Etapa 4: Criar Testes Unitarios em `tests/test_jogo.py`

Agora voce vai ver na pratica por que separar o dominio valeu a pena. Vamos testar vitoria, empate e jogada invalida em milissegundos, sem abrir nenhuma janela!

```python
import unittest

from src.dominio.jogo import JOGADOR_O, JOGADOR_X, JogoDaVelha
from src.dominio.modelos import ResultadoJogada


class TestJogoDaVelha(unittest.TestCase):
    def setUp(self) -> None:
        self.jogo = JogoDaVelha()

    def test_jogada_em_casa_ocupada_deve_retornar_invalida(self) -> None:
        primeiro_resultado = self.jogo.fazer_jogada(0, 0)
        segundo_resultado = self.jogo.fazer_jogada(0, 0)

        self.assertEqual(primeiro_resultado, ResultadoJogada.CONTINUA)
        self.assertEqual(segundo_resultado, ResultadoJogada.INVALIDA)
        self.assertEqual(self.jogo.turno_atual, JOGADOR_O)

    def test_deve_detectar_vitoria_em_linha_horizontal(self) -> None:
        self.jogo.fazer_jogada(0, 0)  # X
        self.jogo.fazer_jogada(1, 0)  # O
        self.jogo.fazer_jogada(0, 1)  # X
        self.jogo.fazer_jogada(1, 1)  # O
        resultado = self.jogo.fazer_jogada(0, 2)  # X vence

        self.assertEqual(resultado, ResultadoJogada.VITORIA)
        self.assertEqual(self.jogo.turno_atual, JOGADOR_X)

    def test_deve_detectar_empate(self) -> None:
        jogadas = [
            (0, 0), (0, 1), (0, 2),
            (1, 1), (1, 0), (1, 2),
            (2, 1), (2, 0), (2, 2),
        ]
        resultado = ResultadoJogada.CONTINUA
        for linha, coluna in jogadas:
            resultado = self.jogo.fazer_jogada(linha, coluna)

        self.assertEqual(resultado, ResultadoJogada.EMPATE)


if __name__ == "__main__":
    unittest.main()
```

Rode os testes no terminal e commite:
```bash
python -m unittest discover -s tests -v
git add tests/test_jogo.py
git commit -m "test: adiciona testes unitarios para regras do jogo"
```

Continue agora na [Parte 2: Infraestrutura, UI e Main](./06b-mao-na-massa-infra-e-ui.md).
