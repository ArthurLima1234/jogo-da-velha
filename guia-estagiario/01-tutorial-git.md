# 01. Tutorial Completo de Git e Fluxo Profissional

Git e a maquina do tempo do programador. Ele permite salvar pontos seguros do seu codigo, trabalhar em funcionalidades novas sem quebrar o que ja funciona e colaborar com outras pessoas sem sobrescrever o trabalho de ninguem.

Hoje, neste repositorio, temos um unico commit chamado `PRIMEIRO COMMIT` e um arquivo `placar.db` solto fora do controle. Vamos corrigir essa base e aprender o fluxo que empresas usam todos os dias.

---

## 1. O Modelo Mental das 4 Areas do Git

Antes de decorar comandos, entenda onde seus arquivos ficam em cada etapa:

```text
[1. Pasta do Projeto]  -- git add -->  [2. Area de Preparacao]  -- git commit -->  [3. Repo Local]  -- git push -->  [4. GitHub/Remoto]
  (Working Directory)                       (Staging Area)                          (.git no PC)                       (origin/main)
```

1. **Working Directory:** E a sua pasta normal no computador (`velha.py`, `placar.db`). Voce edita aqui.
2. **Staging Area (Palco):** E a caixa onde voce coloca **apenas** os arquivos que quer incluir no proximo pacote de alteracoes.
3. **Repositorio Local:** E o historico salvo no seu computador dentro da pasta oculta `.git`. Cada `git commit` cria um marco permanente nesse historico.
4. **Repositorio Remoto (`origin`):** E a copia guardada na nuvem (GitHub, GitLab, Bitbucket) para backup e trabalho em equipe.

---

## 2. Configuracao Inicial (Fazer Uma Vez na Maquina)

Todo commit grava quem fez a alteracao. Confira ou configure seu nome, email e branch padrao:

```bash
git config --global user.name "Seu Nome Completo"
git config --global user.email "seu.email@exemplo.com"
git config --global init.defaultBranch main
git config --list
```

---

## 3. O Arquivo `.gitignore`: O Que NUNCA Deve Ir para o Git

Ao rodar `git status` hoje neste projeto, aparece:

```text
Untracked files:
  placar.db
```

Por que `placar.db` **nao** deve ser enviado ao Git?
- Ele guarda dados locais da sua maquina (suas vitorias de teste). Se outro dev rodar o jogo, vai gerar conflito binario toda vez.
- Arquivos binarios, bancos locais, caches e senhas poluem o historico e causam riscos de seguranca.

A solucao e criar um arquivo chamado `.gitignore` na raiz do projeto listando o que o Git deve ignorar automaticamente:

```gitignore
# Bancos de dados locais
placar.db
*.db
*.sqlite3

# Cache e arquivos compilados do Python
__pycache__/
*.py[cod]

# Ambiente virtual local
.venv/
venv/

# Segredos e variaveis de ambiente
.env
.env.*

# Configuracoes pessoais de editor
.vscode/
.idea/
```

---

## 4. Rotina Diaria Passo a Passo

Estes 7 comandos cobrem 90% do seu trabalho diario com Git:

### Passo 1: Ver o estado atual
```bash
git status
```
Mostra em qual branch voce esta, arquivos modificados (vermelho), arquivos preparados no Staging (verde) e arquivos novos nao rastreados.

### Passo 2: Conferir exatamente o que mudou linha por linha
```bash
git diff
```
Nunca faca commit no escuro. Leia o `git diff` para garantir que nao esqueceu um `print()` de debug ou codigo quebrado.

### Passo 3: Preparar arquivos especificos para o commit
```bash
git add velha.py
git add .gitignore
```
**Cuidado com `git add .`:** Ele adiciona tudo de uma vez. Se houver um arquivo temporario ou senha sem querer na pasta, vai junto. Prefira listar os arquivos ou conferir o `git status` logo depois.

### Passo 4: Registrar o commit
```bash
git commit -m "chore: adiciona gitignore para ignorar banco local"
```

### Passo 5: Conferir o historico
```bash
git log --oneline -n 10
```

### Passo 6 e 7: Sincronizar com o remoto
```bash
git pull origin main
git push origin sua-branch
```
Sempre rode `git pull` antes de comecar uma tarefa nova para pegar o codigo atualizado da equipe.

---

## 5. Conventional Commits (Padrao Profissional de Mensagens)

Compare as duas mensagens abaixo:
- Ruim (atual): `PRIMEIRO COMMIT` ou `ajustes` ou `arrumei bug`
- Profissional: `feat: adiciona reinicio automatico apos vitoria`

O padrao **Conventional Commits** usa o formato `<tipo>: <descricao curta no imperativo>`:

| Tipo | Quando usar | Exemplo real para este projeto |
|---|---|---|
| `feat` | Nova funcionalidade visivel ao sistema | `feat: adiciona testes unitarios para regras do jogo` |
| `fix` | Correcao de bug ou comportamento errado | `fix: impede jogada em casa ja preenchida` |
| `refactor` | Reorganiza codigo sem mudar o comportamento | `refactor: separa interface tkinter da logica do jogo` |
| `docs` | Apenas documentacao ou comentarios | `docs: adiciona guia de estudos para estagiario` |
| `test` | Criacao ou ajuste de testes automatizados | `test: cobre cenario de empate no tabuleiro` |
| `chore` | Configuracao, `.gitignore`, dependencias | `chore: adiciona gitignore para banco sqlite e cache` |
| `style` | Formatacao, espacos, PEP 8 sem mudar logica | `style: aplica padrao pep8 nos imports` |

Regras da mensagem perfeita:
1. Escreva no imperativo, como uma ordem do que o commit faz ("adiciona", "corrige", "remove", nunca "adicionei").
2. Use letras minusculas apos os dois pontos e nao coloque ponto final.
3. Mantenha o titulo curto (ate 50 a 72 caracteres).
4. Um commit deve representar **uma unica mudanca logica**. Nao misture correcao de bug com criacao de tela nova no mesmo commit.

---

## 6. Branches e Pull Requests (Nunca Trabalhe Direto na `main`)

A branch `main` e a versao oficial e estavel do projeto. Em empresas, ela e protegida: voce cria uma branch paralela para sua tarefa, trabalha nela e abre um **Pull Request (PR)** para a equipe revisar antes de juntar na `main`.

```bash
# Criar e entrar em uma nova branch a partir da main
git switch -c feat/refatorar-jogo

# Conferir em qual branch voce esta
git branch

# Enviar sua branch para o GitHub
git push -u origin feat/refatorar-jogo
```

Padrao comum para nomes de branches:
- `feat/nome-da-funcionalidade`
- `fix/descricao-do-bug`
- `refactor/nome-do-modulo`
- `docs/nome-da-documentacao`

---

## 7. Como Desfazer Erros Comuns Sem Panico

| Situacao | Comando seguro | O que ele faz |
|---|---|---|
| Editou um arquivo e quer descartar | `git restore nome_arquivo.py` | Volta o arquivo ao ultimo commit |
| Deu `git add` no arquivo errado | `git restore --staged nome_arquivo.py` | Tira do Staging sem apagar suas edicoes |
| Errou o texto do ultimo commit (antes do push) | `git commit --amend -m "nova mensagem"` | Corrige a mensagem do ultimo commit local |
| Quer guardar mudancas temporarias sem commitar | `git stash` e depois `git stash pop` | Guarda rascunho na gaveta e devolve depois |

**Regras de ouro:**
- Nunca use `git push --force` na `main`.
- Nunca rode `git reset --hard` sem ter certeza absoluta de que quer perder alteracoes nao commitadas.

---

## 8. Exercicio Pratico (Faca Agora no Terminal)

1. Crie o arquivo `.gitignore` na raiz do projeto com o conteudo da Secao 3.
2. Rode `git status` e observe que `placar.db` sumiu da lista de arquivos pendentes.
3. Crie uma branch de trabalho: `git switch -c refactor/arquitetura-em-camadas`.
4. Adicione e commite apenas o `.gitignore`:
   ```bash
   git add .gitignore
   git commit -m "chore: adiciona gitignore para banco local e cache python"
   ```
5. Rode `git log --oneline -n 5` para ver seu primeiro commit profissional no historico.

Proximo passo: [Modulo 02 - Clean Code e Funcoes Limpas](./02-clean-code-e-funcoes.md).
