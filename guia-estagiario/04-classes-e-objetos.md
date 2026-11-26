# 04. Classes, Objetos e Responsabilidade Unica

Muitos iniciantes ou criam zero classes (tudo em funcoes soltas) ou enfiam o programa inteiro dentro de uma unica classe gigante. Aqui voce vai aprender quando criar uma classe, como estrutura-la com elegancia em Python e como dividir uma "Classe Deus" em classes especializadas.

---

## 1. Funcao Solta vs Classe: Quando Usar Cada Uma?

Use uma **funcao pura** quando voce so precisa transformar uma entrada em uma saida, sem guardar estado entre chamadas:
```python
def formatar_texto_placar(placar: Placar) -> str:
    return f"X: {placar.vitorias_x}  |  Empates: {placar.empates}  |  O: {placar.vitorias_o}"
```

Use uma **classe** quando voce tem **dados (estado)** e **acoes (comportamento)** que vivem juntos e mudam ao longo do tempo:
- O **Jogo** guarda um `tabuleiro` e um `turno_atual`, e oferece acoes como `fazer_jogada()` e `reiniciar()`.
- O **Repositorio** guarda o `caminho_db`, e oferece acoes como `carregar()` e `salvar()`.
- A **Janela** guarda os botoes do Tkinter, e reage a cliques do usuario.

---

## 2. Anatomia de Uma Classe Limpa em Python

```python
class RepositorioPlacar:
    """Persiste e recupera os dados do placar em banco SQLite."""

    def __init__(self, caminho_db: Path) -> None:
        self.caminho_db = caminho_db

    def inicializar(self) -> None:
        ...

    def carregar(self) -> Placar:
        ...

    def salvar(self, placar: Placar) -> None:
        ...

    def _conectar(self) -> sqlite3.Connection:
        return sqlite3.connect(self.caminho_db)
```

Observe a estrutura:
1. **Docstring curta:** Explica o papel da classe em uma frase.
2. **`__init__` enxuto:** Apenas recebe e guarda os atributos iniciais. Evite disparar janela grafica ou fazer mil consultas pesadas dentro do `__init__`.
3. **Metodos publicos primeiro:** O que o resto do programa chama (`inicializar`, `carregar`, `salvar`).
4. **Metodos internos (`_`) por ultimo:** Detalhes internos como `_conectar`.

---

## 3. `@dataclass` e `Enum`: Pare de Usar Dicionarios Frageis

No `velha.py` atual (linha 45), o placar e um dicionario comum:

```python
{"X": 0, "O": 0, "E": 0}
```

Qual o problema disso? Se voce digitar `self.placar["x"]` ou `self.placar["empate"]` sem querer, o programa so descobre o erro quando quebra em execucao (`KeyError`). Alem disso, o editor nao consegue sugerir os campos no autocomplete.

Com `@dataclass` (da biblioteca padrao do Python), voce cria uma classe de dados tipada em 5 linhas:

```python
from dataclasses import dataclass
from enum import Enum


class ResultadoJogada(Enum):
    CONTINUA = "continua"
    VITORIA = "vitoria"
    EMPATE = "empate"
    INVALIDA = "invalida"


@dataclass
class Placar:
    vitorias_x: int = 0
    vitorias_o: int = 0
    empates: int = 0

    def registrar_vitoria(self, jogador: str) -> None:
        if jogador == "X":
            self.vitorias_x += 1
        elif jogador == "O":
            self.vitorias_o += 1

    def zerar(self) -> None:
        self.vitorias_x = 0
        self.vitorias_o = 0
        self.empates = 0
```

Vantagens imediatas:
- `placar.vitorias_x` tem autocomplete e verificacao de tipo.
- `ResultadoJogada.VITORIA` e impossivel de confundir com texto digitado errado (`"vitoria"` vs `"Vitoria"`).

---

## 4. Principio da Responsabilidade Unica (SRP)

O **S** do famoso acrônimo **SOLID** significa *Single Responsibility Principle*: **uma classe deve ter apenas um motivo para mudar**.

Analise quantos motivos a classe `JogoDaVelha` do `velha.py` atual tem para mudar:
1. Se o chefe pedir para trocar SQLite por PostgreSQL ou JSON -> voce mexe em `velha.py`.
2. Se o designer pedir para trocar Tkinter por uma API Web ou terminal -> voce mexe em `velha.py`.
3. Se uma regra mudar (ex: tabuleiro 4x4 ou bot inteligente) -> voce mexe em `velha.py`.

Tres motivos diferentes na mesma classe! Isso se chama **Classe Deus** (God Class).

### O Erro de Encapsulamento em `velha.py`

Olhe a linha 110 de `velha.py`:

```python
self.botoes[i][0]["text"] == self.botoes[i][1]["text"] == self.botoes[i][2]["text"] != ""
```

Aqui a regra de negocio depende de um botao visual do Tkinter (`tk.Button`)! Se voce quiser criar um teste automatizado para garantir que a vitoria na diagonal funciona, o teste e obrigado a abrir uma janela de desktop. Isso trava testes rapidos e impede reaproveitar o jogo em um site ou terminal.

### A Solucao: Estado Puro Dentro de `JogoDaVelha`

Na classe `JogoDaVelha` refatorada, o estado fica em uma matriz simples de strings Python (`list[list[str]]`), sem nenhum `import tkinter` e sem `import sqlite3`:

```python
self.tabuleiro: list[list[str]] = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""],
]
```

Agora voce divide o sistema em **3 classes especialistas**, cada uma com exatamente 1 motivo para mudar:

1. **`JogoDaVelha` (`src/dominio/jogo.py`):** So entende regras do jogo (matriz do tabuleiro, turno, jogada valida, vitoria, empate, reiniciar).
2. **`RepositorioPlacar` (`src/infra/repositorio_placar.py`):** So entende de banco SQLite (criar tabela, carregar `Placar`, salvar `Placar`).
3. **`JanelaJogo` (`src/ui/janela_jogo.py`):** So entende de interface Tkinter (botoes, cores, rotulo, popup, ouvir cliques).

---

## 5. Exercicio Pratico: Contrato das 3 Classes

Antes de ir para o Modulo 05, responda sem olhar o codigo final:
1. A classe `JogoDaVelha` deve saber o caminho do arquivo `placar.db`? Por que?
2. A classe `RepositorioPlacar` deve saber de quem e o turno atual (`"X"` ou `"O"`)? Por que?
3. Se amanha voce quiser criar uma versao do jogo no terminal (`print` e `input`) usando a mesma logica, quais das 3 classes voce reaproveita intactas e qual voce substitui?

Proximo passo: [Modulo 05 - Arquitetura, Dependencias e Imports](./05-arquitetura-dependencias-e-imports.md).
