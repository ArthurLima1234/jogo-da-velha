# Trilha de Evolucao: Do Primeiro Codigo ao Padrao Profissional

Bem-vindo ao guia pratico de engenharia de software construido diretamente sobre o seu projeto de Jogo da Velha (`velha.py`).

O objetivo desta trilha nao e decorar teoria solta. A ideia e pegar um codigo que **ja funciona** (o seu jogo) e transforma-lo, passo a passo, em um projeto organizado, testavel e versionado do jeito que equipes reais esperam no dia a dia de trabalho.

---

## 1. Diagnostico Honesto do Projeto Atual

Fazer o jogo rodar do zero ja e um excelente primeiro passo: voce integrou interface grafica (`tkinter`), banco de dados (`sqlite3`) e regras do jogo. Agora, olhando com lentes profissionais, existem quatro pontos de melhoria muito comuns em quem esta comecando:

1. **Git e Versionamento:** O unico commit do historico se chama `PRIMEIRO COMMIT`, nao existe `.gitignore` e o arquivo `placar.db` esta solto na pasta sem controle adequado.
2. **Tudo em um unico arquivo (`velha.py`):** Interface grafica, SQL do SQLite e regras de vitoria ou empate estao misturados dentro da mesma classe `JogoDaVelha` (uma "Classe Deus").
3. **Acoplamento forte com a tela:** O metodo `checar_vitoria()` le diretamente o texto dos botoes do Tkinter (`self.botoes[i][0]["text"]`). Sem abrir uma janela grafica, e impossivel testar se a logica do jogo funciona.
4. **Nomenclatura e dados frageis:** Mistura de abreviacoes (`btn_zerar`, `lbl_placar`, `"E"`), mistura de idiomas (`row` e `linha`) e placar salvo em um dicionario solto (`{"X": 0, "O": 0, "E": 0}`).

---

## 2. Ordem Recomendada de Estudo

Siga os guias na ordem abaixo. Cada modulo termina com um exercicio pratico para voce aplicar no proprio repositorio.

| Ordem | Guia | O que voce vai dominar |
|---|---|---|
| 01 | [Tutorial de Git e Fluxo Profissional](./01-tutorial-git.md) | `.gitignore`, staging, commits semanticos, branches e seguranca no Git |
| 02 | [Clean Code e Funcoes Limpas](./02-clean-code-e-funcoes.md) | Funcoes pequenas, Guard Clauses, constantes, PEP 8 e Type Hints |
| 03 | [Nomenclaturas e Padroes de Codigo](./03-nomenclaturas-e-padroes.md) | `snake_case`, `PascalCase`, verbos, booleanos e consistencia de idioma |
| 04 | [Classes, Objetos e Responsabilidade Unica](./04-classes-e-objetos.md) | Quando criar classes, `@dataclass`, `Enum`, encapsulamento e SRP |
| 05 | [Arquitetura, Dependencias e Imports](./05-arquitetura-dependencias-e-imports.md) | Camadas (`dominio`, `infra`, `ui`), injecao de dependencia e imports |
| 06 | [Mao na Massa (Parte 1): Dominio e Testes](./06-mao-na-massa-jogo-da-velha.md) | `.gitignore`, branch, modelos, regras puras e testes unitarios |
| 06b | [Mao na Massa (Parte 2): Infra, UI e Main](./06b-mao-na-massa-infra-e-ui.md) | SQLite isolado, Tkinter com injecao de dependencia e `main.py` |
| 07 | [Padrao Universal de Trabalho](./07-padrao-universal-de-trabalho.md) | Checklist e padroes para levar a qualquer empresa ou linguagem |

---

## 3. Como Estudar Cada Modulo

Para tirar o maximo proveito desta trilha, siga este ciclo em todos os guias:

1. **Leia comparando com o codigo atual:** Abra `velha.py` ao lado do guia para enxergar exatamente onde cada exemplo aparece no seu arquivo.
2. **Digite os comandos e codigos:** Nao copie e cole no automatico. Digitar ajuda a fixar a sintaxe, os imports e os comandos do terminal.
3. **Valide sempre no terminal:** Depois de cada mudanca pequena, rode o comando de teste ou execute o jogo. Nunca acumule dez alteracoes sem testar.
4. **Faca commits pequenos e claros:** Cada etapa concluida no modulo 06 gera um commit limpo e facil de revisar.

---

## 4. Visao da Arquitetura Final

Ao concluir o modulo 06, seu repositorio tera saide de um arquivo unico para uma estrutura limpa e modular:

```text
jogo-da-velha/
|-- .gitignore
|-- main.py
|-- src/
|   |-- __init__.py
|   |-- dominio/
|   |   |-- __init__.py
|   |   |-- modelos.py
|   |   `-- jogo.py
|   |-- infra/
|   |   |-- __init__.py
|   |   `-- repositorio_placar.py
|   `-- ui/
|       |-- __init__.py
|       `-- janela_jogo.py
|-- tests/
|   |-- __init__.py
|   `-- test_jogo.py
`-- guia-estagiario/
```

Comece agora pelo [Modulo 01 - Tutorial de Git e Fluxo Profissional](./01-tutorial-git.md).
