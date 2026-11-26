# 03. Nomenclaturas e Padroes de Codigo

Uma frase famosa da computacao diz que existem apenas duas coisas dificeis na area: invalidacao de cache e **dar nome as coisas**. Um bom nome elimina a necessidade de comentarios e revela imediatamente a intencao do autor.

---

## 1. Os 4 Estilos de Escrita (Case Styles)

Cada linguagem tem uma convencao para saber, so de bater o olho, se um identificador e uma classe, uma variavel ou uma constante:

| Estilo | Formato | Onde usar em Python | Onde usar em JS / TypeScript |
|---|---|---|---|
| `snake_case` | `carregar_placar` | Variaveis, funcoes, metodos, arquivos, pastas | Pouco usado (apenas chaves JSON/banco) |
| `PascalCase` | `RepositorioPlacar` | Classes, Dataclasses, Enums, Excecoes | Classes, Componentes React/Vue, Interfaces, Types |
| `UPPER_SNAKE_CASE` | `TAMANHO_TABULEIRO` | Constantes globais e de modulo | Constantes globais de configuracao |
| `camelCase` | `carregarPlacar` | **Nao usar em Python** (PEP 8 reprova) | Variaveis, funcoes, metodos, props |

Em Java e C#, classes e metodos costumam usar `PascalCase` (em C#) ou `camelCase` para metodos (em Java). Sempre siga a convencao oficial da linguagem do projeto em que voce entrou.

---

## 2. Regras de Ouro por Tipo de Elemento

### Variaveis e Atributos: Use Substantivos Claros
Evite abreviacoes cripticas que obrigam o colega a decifrar siglas:

| No `velha.py` atual | Por que melhorar | Nome profissional |
|---|---|---|
| `btn_zerar` | Abreviacao desnecessaria (`btn`) | `botao_zerar` |
| `lbl_placar` | Abreviacao desnecessaria (`lbl`) | `rotulo_placar` |
| `row` (na linha 41) | Mistura ingles no meio de codigo em portugues | `registro` ou `linha_banco` |
| `"E"` no placar | Letra solta pode confundir com erro/empate | Atributo `empates` na classe `Placar` |
| `r`, `c` | Letras de 1 caractere fora de laco matematico | `linha`, `coluna` |

Excecao aceita: variaveis de indice curto em lacos muito pequenos (`i` em `for i in range(3)`) ou `conn` dentro de blocos curtos de conexao de banco.

### Funcoes e Metodos: Use Verbos no Infinitivo
Uma funcao **faz** algo. O nome deve responder "o que ela executa?":
- Bom: `inicializar_banco()`, `carregar_placar()`, `fazer_jogada()`, `reiniciar()`
- Ruim: `placar()`, `vitoria()`, `dados()`, `processar()` (vago demais)

### Booleanos e Perguntas: Use Prefixos Sim/Nao
Variaveis e funcoes que retornam `True` ou `False` devem soar como uma pergunta:
- `esta_vazia(linha, coluna)` -> `True` ou `False`
- `tem_vencedor` -> `True` ou `False`
- `pode_jogar` -> `True` ou `False`
- `verificar_vitoria()` / `verificar_empate()` -> retorno `bool`

### Classes: Use Substantivos no Singular
Uma classe representa uma entidade ou um responsavel no sistema:
- Bom: `JogoDaVelha`, `RepositorioPlacar`, `JanelaJogo`, `Placar`
- Ruim: `GerenciarJogo` (verbo), `Jogos` (plural, a menos que seja uma colecao), `Utils` ou `Helpers` (vira lixao de funcoes sem dono)

### Constantes: Tudo Maiusculo com Underscore
```python
TAMANHO_TABULEIRO = 3
JOGADOR_X = "X"
JOGADOR_O = "O"
NOME_ARQUIVO_BANCO = "placar.db"
```

### Arquivos e Pastas: Minusculos, Sem Espacos e Sem Acentos
- Bom: `repositorio_placar.py`, `janela_jogo.py`, `test_jogo.py`
- Ruim: `Repositorio Placar.py`, `JogoDaVelha.py`, `funções.py`

Por que evitar acentos e espacos em nomes de arquivos e pastas? Porque ferramentas de terminal, servidores Linux e sistemas de deploy podem quebrar com caracteres especiais ou caminhos com espaco.

---

## 3. Consistencia de Idioma

No `velha.py`, ha uma mistura constante de portugues e ingles:
- `root`, `row`, `messagebox` (ingles das bibliotecas, ok)
- `self.turno`, `self.caminho_db`, `self.botoes` (portugues)
- `btn_zerar`, `lbl_placar` (siglas em ingles)
- `lambda r=linha, c=coluna` (`r` de *row* recebendo `linha`)

**Regra de equipe:** Antes de escrever codigo em um projeto, pergunte qual e o idioma padrao do dominio:
- Se o projeto da empresa usa ingles (padrao mais comum no mercado): `Board`, `ScoreRepository`, `make_move()`.
- Se o projeto e em portugues (como este projeto de estudo): mantenha **100% do seu codigo** em portugues consistente (`RepositorioPlacar`, `JanelaJogo`, `fazer_jogada`, `botao_zerar`). Nunca misture `linha` com `row` no mesmo metodo.

---

## 4. Como Nomear Metodos Internos (Privados)

Em Python, nao existe palavra-chave `private` como em Java ou C#. A convencao universal e colocar **um underline (`_`) na frente** do nome para avisar aos outros programadores: "este metodo e de uso interno da classe, nao chame de fora":

- Metodos publicos (contrato da classe): `fazer_jogada()`, `reiniciar()`, `carregar()`, `salvar()`
- Metodos internos (detalhe de implementacao): `_alternar_turno()`, `_conectar()`, `_criar_tabuleiro()`, `_atualizar_botao()`

---

## 5. Exercicio Pratico: Tabela de Renomeacao

Antes de olhar o Modulo 04, tente preencher mentalmente ou em um arquivo de notas como voce renomearia os itens abaixo encontrados em `velha.py` para o padrao limpo:

| Codigo atual em `velha.py` | Problema encontrado | Sua sugestao melhorada |
|---|---|---|
| `def checar_vitoria(self)` | Mistura giria/ingles aportuguesado (`checar`) | `verificar_vitoria` |
| `self.lbl_placar` | Abreviacao criptica `lbl` | `self.rotulo_placar` |
| `self.btn_zerar` | Abreviacao criptica `btn` | `self.botao_zerar` |
| `{"X": 0, "O": 0, "E": 0}` | Chave `"E"` ambigua e dicionario sem tipagem | Classe `Placar(vitorias_x, vitorias_o, empates)` |
| `lambda r=linha, c=coluna` | Mistura `r`/`c` com `linha`/`coluna` | `lambda lin=linha, col=coluna` ou funcao auxiliar |
| `def clicar(self, linha, coluna)` | Verbo vago demais para o que faz | `_ao_clicar_casa` (na UI) e `fazer_jogada` (no dominio) |

Proximo passo: [Modulo 04 - Classes, Objetos e Responsabilidade Unica](./04-classes-e-objetos.md).
