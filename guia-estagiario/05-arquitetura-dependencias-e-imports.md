# 05. Arquitetura, Dependencias e Imports

Depois de saber criar funcoes e classes limpas, a proxima duvida de todo estagiario e: **como organizar varios arquivos em pastas, como conectar as classes sem acoplar tudo de novo e como funcionam os `import` sem dar erro?**

---

## 1. Arquitetura em Camadas (Separacao de Responsabilidades)

Em vez de um unico `velha.py`, organizamos o projeto em tres camadas bem definidas dentro de `src/`:

```text
jogo-da-velha/
|-- main.py                          # Ponto de entrada: monta e inicia o app
|-- src/
|   |-- __init__.py
|   |-- dominio/                     # Coracao: regras de negocio puras
|   |   |-- __init__.py
|   |   |-- modelos.py               # Placar e ResultadoJogada
|   |   `-- jogo.py                  # Classe JogoDaVelha
|   |-- infra/                       # Mundo externo: banco de dados, arquivos, APIs
|   |   |-- __init__.py
|   |   `-- repositorio_placar.py    # Classe RepositorioPlacar (SQLite)
|   `-- ui/                          # Apresentacao: telas e interacao com usuario
|       |-- __init__.py
|       `-- janela_jogo.py           # Classe JanelaJogo (Tkinter)
`-- tests/                           # Testes automatizados
    |-- __init__.py
    `-- test_jogo.py
```

---

## 2. A Regra de Ouro das Dependencias

Imagine uma cozinha de restaurante:
- O **coracao (Dominio)** e o livro de receitas: ele nao sabe se o pedido veio pelo balcao, pelo aplicativo ou pelo garcom.
- A **Infraestrutura** e a despensa / estoque onde os dados sao guardados.
- A **Interface (UI)** e o salao com as mesas e o cardapio.

Por isso, as setas de dependencia so podem apontar em **uma direcao**:

```text
    [ main.py (Montagem) ]
       /       |       \
      v        v        v
  [ ui ]   [ infra ]  [ dominio ]
     \         |         ^
      \------->+---------/
```

Traduzindo em regra pratica de `import`:
- `ui` pode importar de `dominio` e `infra` (ou receber as instancias prontas).
- `infra` pode importar modelos de `dominio` (ex: `Placar`).
- **`dominio` NUNCA importa `ui` nem `infra`.** O coracao do seu sistema fica 100% independente de framework e banco de dados.

---

## 3. Injecao de Dependencias (Sem Misterio)

O que significa "Injecao de Dependencias"? E muito mais simples do que o nome parece:

**Sem injecao (acoplado):** A janela cria suas proprias dependencias escondidas la dentro:
```python
class JanelaJogo:
    def __init__(self, root: tk.Tk) -> None:
        self.jogo = JogoDaVelha()
        self.repositorio = RepositorioPlacar(Path("placar.db"))
```
Problema: a `JanelaJogo` ficou amarrada para sempre ao caminho `"placar.db"` real e a uma instancia fixa de `JogoDaVelha`.

**Com injecao (desacoplado):** Quem cria `JanelaJogo` entrega as pecas prontas pelo construtor (`__init__`):
```python
class JanelaJogo:
    def __init__(
        self,
        root: tk.Tk,
        jogo: JogoDaVelha,
        repositorio: RepositorioPlacar,
    ) -> None:
        self.root = root
        self.jogo = jogo
        self.repositorio = repositorio
```

E onde tudo se conecta? Em um unico lugar chamado **Composition Root**, que no nosso projeto e o `main.py`:

```python
from pathlib import Path
import tkinter as tk

from src.dominio.jogo import JogoDaVelha
from src.infra.repositorio_placar import RepositorioPlacar
from src.ui.janela_jogo import JanelaJogo


def main() -> None:
    caminho_db = Path(__file__).resolve().parent / "placar.db"

    repositorio = RepositorioPlacar(caminho_db)
    repositorio.inicializar()

    jogo = JogoDaVelha()

    root = tk.Tk()
    JanelaJogo(root=root, jogo=jogo, repositorio=repositorio)
    root.mainloop()


if __name__ == "__main__":
    main()
```

Repare como `main.py` tem menos de 25 linhas e mostra o filme inteiro do sistema: cria o repositorio, inicializa o banco, cria o jogo, cria a janela passando ambos e inicia o loop grafico.

---

## 4. Guia Definitivo de Imports em Python

### O que e o arquivo `__init__.py`?
Quando uma pasta contem um arquivo `__init__.py` (mesmo vazio), o Python passa a enxerga-la como um **pacote** importavel. Por isso criamos `__init__.py` dentro de `src/`, `src/dominio/`, `src/infra/`, `src/ui/` e `tests/`.

### Imports Absolutos vs Relativos
- **Import absoluto (prefira sempre):** Parte da raiz do projeto:
  ```python
  from src.dominio.jogo import JogoDaVelha
  from src.dominio.modelos import Placar, ResultadoJogada
  ```
- **Import relativo:** Usa pontos (`from .modelos import Placar`). Funciona dentro de pacotes, mas confunde iniciantes e falha se voce rodar um arquivo isolado diretamente.

**Dica de ouro para rodar o projeto:** Execute sempre a partir da raiz do repositorio (`python main.py` ou `python -m unittest discover -s tests`). Assim o Python inclui a raiz no `sys.path` e todos os imports `from src...` funcionam sem erro `ModuleNotFoundError`.

### Ordem Oficial dos Imports (PEP 8)
Divida o topo do arquivo em **3 grupos**, separados por **1 linha em branco**, em ordem alfabetica dentro de cada grupo:

```python
# Grupo 1: Biblioteca padrao do Python (ja vem instalada)
from pathlib import Path
import sqlite3

# Grupo 2: Bibliotecas externas instaladas via pip (se houver)
# import requests

# Grupo 3: Modulos do seu proprio projeto
from src.dominio.modelos import Placar
```

### Nunca use `from modulo import *`
Se voce escreve `from tkinter import *`, traz dezenas de nomes invisiveis para o arquivo, dificulta saber de onde cada funcao veio e pode sobrescrever funcoes suas sem aviso. Importe sempre explicitamente (`import tkinter as tk` ou `from tkinter import messagebox`).

### O Que e Import Circular e Como Evitar
Acontece quando o arquivo A importa o arquivo B, e o arquivo B importa o arquivo A ao mesmo tempo:

```text
jogo.py  ---> importa ---> janela_jogo.py  ---> importa ---> jogo.py  (ERRO!)
```

O Python trava com `ImportError: cannot import name ... from partially initialized module`.
Se voce respeitar a **Regra de Ouro das Dependencias** (secao 2), o fluxo e sempre uma via de mao unica e **import circular nunca acontece**. Quando surgir um import circular na sua carreira, e sinal de que alguma classe esta com responsabilidade misturada ou faltou extrair um arquivo `modelos.py`.

---

## 5. Exercicio Pratico

Sem olhar o Modulo 06 ainda, liste quais `import` cada um destes arquivos precisara ter:
1. `src/dominio/modelos.py`
2. `src/dominio/jogo.py`
3. `src/infra/repositorio_placar.py`
4. `src/ui/janela_jogo.py`

Confirme: em algum momento `src/dominio/jogo.py` precisou importar `tkinter` ou `sqlite3`? Se a resposta for "nao", voce entendeu arquitetura limpa.

Proximo passo: [Modulo 06 - Mao na Massa: Refatorando o Jogo da Velha](./06-mao-na-massa-jogo-da-velha.md).
