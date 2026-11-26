# 02. Clean Code e Funcoes Limpas

Codigo limpo nao e frescura estetica. Na vida real, voce passa cerca de 80% do tempo **lendo** codigo antigo (seu ou de colegas) e apenas 20% escrevendo codigo novo. Escrever codigo limpo e ter respeito por quem vai ler depois, inclusive voce mesmo daqui a tres meses.

---

## 1. Funcoes Pequenas e com Uma Unica Responsabilidade

Uma funcao deve fazer **uma coisa**, fazer bem feito e fazer **apenas** essa coisa.

Veja o metodo `clicar()` do arquivo `velha.py` atual (linhas 88 a 106):

```python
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
```

Quantas responsabilidades existem aqui dentro? Seis!
1. Verificar se a casa esta livre.
2. Pintar o botao na tela com cor e letra.
3. Verificar vitoria ou empate (regra do jogo).
4. Atualizar pontos do placar e salvar no SQLite.
5. Exibir popup para o usuario.
6. Trocar turno ou reiniciar tabuleiro.

Alem disso, repare que as linhas 94-98 e 100-104 repetem quase exatamente os mesmos passos (`salvar_placar()`, `atualizar_placar_ui()`, `messagebox`, `reiniciar()`). Quando uma regra muda, voce precisa lembrar de alterar em dois lugares.

### Como decompor em funcoes menores

Na nova versao, o evento de clique da interface apenas coordena chamadas claras:

```python
def _ao_clicar_casa(self, linha: int, coluna: int) -> None:
    jogador_da_jogada = self.jogo.turno_atual
    resultado = self.jogo.fazer_jogada(linha, coluna)

    if resultado == ResultadoJogada.INVALIDA:
        return

    self._atualizar_botao(linha, coluna, jogador_da_jogada)

    if resultado in (ResultadoJogada.VITORIA, ResultadoJogada.EMPATE):
        self._finalizar_rodada(resultado, jogador_da_jogada)
```

Cada funcao auxiliar cuida apenas da sua tarefa em 5 a 10 linhas. Fica facil ler de cima para baixo como se fosse um resumo em portugues.

---

## 2. Guard Clauses (Retorno Antecipado)

Repare como no `velha.py` todo o metodo `clicar()` esta empurrado para a direita dentro de um `if` gigante:

```python
# ANTES: codigo "hadouken" (vai empurrando para a direita)
def clicar(self, linha, coluna):
    if self.botoes[linha][coluna]["text"] == "":
        # 18 linhas indentadas aqui dentro...
```

Com **Guard Clause** (clausula de guarda), voce verifica o caso invalido primeiro e sai da funcao imediatamente com `return`:

```python
# DEPOIS: plano, direto e facil de ler
def fazer_jogada(self, linha: int, coluna: int) -> ResultadoJogada:
    if self.tabuleiro[linha][coluna] != "":
        return ResultadoJogada.INVALIDA

    self.tabuleiro[linha][coluna] = self.turno_atual

    if self.verificar_vitoria():
        return ResultadoJogada.VITORIA

    if self.verificar_empate():
        return ResultadoJogada.EMPATE

    self._alternar_turno()
    return ResultadoJogada.CONTINUA
```

Regra pratica: evite mais de **2 niveis de aninhamento** (`if` dentro de `for` dentro de `if`). Se passar disso, extraia uma funcao ou use retorno antecipado.

---

## 3. Elimine Numeros e Strings Magicos

No `velha.py`, valores como `3`, `"X"`, `"O"`, `"E"`, `"blue"` e `"red"` aparecem espalhados pelo codigo sem explicacao. Se voce errar uma letra e digitar `"x"` minusculo em um lugar, o jogo quebra em silencio.

Solucao: crie constantes em `UPPER_SNAKE_CASE` no topo do modulo:

```python
TAMANHO_TABULEIRO = 3
JOGADOR_X = "X"
JOGADOR_O = "O"
CASA_VAZIA = ""

COR_JOGADOR_X = "blue"
COR_JOGADOR_O = "red"
```

---

## 4. Substitua Codigo Repetitivo por Estruturas de Dados

Olhe para `checar_vitoria()` em `velha.py` (linhas 107 a 137): sao 30 linhas repetindo comparacoes de `self.botoes[a][b]["text"]`.

Podemos declarar todas as 8 combinacoes vencedoras em uma constante e usar um unico laco:

```python
COMBINACOES_VITORIA = (
    # Linhas horizontais
    ((0, 0), (0, 1), (0, 2)),
    ((1, 0), (1, 1), (1, 2)),
    ((2, 0), (2, 1), (2, 2)),
    # Colunas verticais
    ((0, 0), (1, 0), (2, 0)),
    ((0, 1), (1, 1), (2, 1)),
    ((0, 2), (1, 2), (2, 2)),
    # Diagonais
    ((0, 0), (1, 1), (2, 2)),
    ((0, 2), (1, 1), (2, 0)),
)


def verificar_vitoria(self) -> bool:
    for pos1, pos2, pos3 in COMBINACOES_VITORIA:
        valor = self.tabuleiro[pos1[0]][pos1[1]]
        if valor == CASA_VAZIA:
            continue
        if (
            valor == self.tabuleiro[pos2[0]][pos2[1]]
            and valor == self.tabuleiro[pos3[0]][pos3[1]]
        ):
            return True
    return False
```

Sai de 30 linhas cheias de repeticao para uma tabela clara e um laco simples.

---

## 5. Type Hints e Estilo PEP 8 no Python

Em equipes profissionais de Python, toda funcao nova deve informar os tipos de entrada e saida (**Type Hints**). Isso ajuda o editor a completar codigo e evita bugs de tipo antes mesmo de rodar o programa:

```python
# Sem tipos: quem le precisa adivinhar o que retorna
def carregar_placar(self):
    ...

# Com Type Hints: contrato claro na assinatura
def carregar(self) -> Placar:
    ...
```

Padroes essenciais da **PEP 8** (guia oficial de estilo do Python) que falharam em `velha.py`:
- **Espacamento vertical:** Deixe **2 linhas em branco** antes e depois de classes e funcoes de nivel superior; deixe **1 linha em branco** entre metodos dentro de uma classe. (No `velha.py`, todos os metodos estao colados sem linha em branco.)
- **Espacos simples:** Escreva `return False`, nunca `return  False` (linha 142 do `velha.py`).
- **Linha em branco no final:** Todo arquivo `.py` deve terminar com uma unica quebra de linha vazia.
- **Teto de tamanho:** Mantenha cada arquivo abaixo de **250 a 300 linhas**. Se passar disso, esta na hora de dividir em outro modulo.

---

## 6. Comentarios: Explique o "Por Que", Nao o "O Que"

- **Comentario inutil (ruido):**
  ```python
  # Soma 1 ao placar de X
  placar.vitorias_x += 1
  ```
- **Comentario util (contexto de decisao):**
  ```python
  # Usa lambda com valores padrao r=linha, c=coluna para capturar o indice
  # da iteracao atual, evitando que todos os botoes apontem para (2, 2).
  ```

Se voce sentiu vontade de escrever um comentario explicando o que um bloco complicado faz, primeiro pergunte se nao e melhor extrair esse bloco para uma funcao com um bom nome.

---

## 7. Exercicio Pratico

Abra o arquivo `velha.py` e responda no papel ou em um bloco de notas:
1. Em `checar_empate()` (linhas 138-143), e possivel reescrever os dois `for` usando a funcao nativa `all()` do Python em 2 linhas?
2. Quantas linhas em branco faltam entre os metodos de `velha.py` para respeitar a PEP 8?
3. Liste todas as strings e numeros magicos presentes em `velha.py`.

Proximo passo: [Modulo 03 - Nomenclaturas e Padroes de Codigo](./03-nomenclaturas-e-padroes.md).
