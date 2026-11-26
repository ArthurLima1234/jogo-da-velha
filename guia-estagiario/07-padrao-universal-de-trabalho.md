# 07. Padrao Universal de Trabalho (Para Qualquer Empresa)

Linguagens e frameworks mudam a cada dois ou tres anos. Os habitos deste guia nao mudam. Se voce aplicar o padrao abaixo em Python, TypeScript, Java, Go ou C#, qualquer time tecnico vai reconhecer maturidade no seu trabalho logo nas primeiras semanas.

---

## 1. Estrutura Padrao de Qualquer Repositorio Profissional

Sempre que iniciar um projeto novo (ou entrar em um existente), procure e mantenha estas pastas e arquivos na raiz:

```text
meu-projeto/
|-- .gitignore          # Bloqueia cache, bancos locais, .env e dependencias
|-- .env.example        # Modelo das variaveis de ambiente (SEM senhas reais)
|-- README.md           # Como instalar, configurar e rodar o projeto
|-- requirements.txt    # Ou pyproject.toml / package.json (lista de pacotes)
|-- src/                # Codigo-fonte organizado por responsabilidade
|-- tests/              # Testes automatizados espelhando a pasta src/
`-- docs/               # Documentacao tecnica ou diagramas de arquitetura
```

---

## 2. Gestao de Ambiente, Dependencias e Segredos

1. **Nunca instale bibliotecas no sistema global:** Em Python, crie sempre um ambiente virtual isolado por projeto:
   ```bash
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # Linux/Mac: source .venv/bin/activate
   ```
   Em Node.js, o `node_modules` ja fica isolado na pasta do projeto e vai no `.gitignore`.
2. **Registre as dependencias:** Sempre salve o que o projeto precisa (`requirements.txt` ou `pyproject.toml` em Python, `package.json` em Node) para que qualquer colega consiga rodar o projeto com um unico comando.
3. **Zero segredos no codigo e no Git:** Senhas de banco, chaves de API e tokens **nunca** ficam escritos no codigo (`API_KEY = "12345"`) nem vao para o Git. Use variaveis de ambiente (`.env` listado no `.gitignore`) e deixe apenas um `.env.example` com valores ficticios.

---

## 3. Guia de Sobrevivencia para Debugar Erros (Sem Chutar)

Quando o programa quebrar no terminal, resista a vontade de sair alterando linhas no escuro. Siga estes 4 passos:

1. **Leia o erro inteiro de baixo para cima:** No Python, a ultima linha mostra o tipo do erro (`ModuleNotFoundError`, `TypeError`, `KeyError`) e a mensagem. A linha logo acima aponta exatamente o arquivo e o numero da linha onde quebrou.
2. **Reproduza o erro antes de mexer:** Anote exatamente o que voce fez para o bug acontecer. Se voce nao consegue reproduzir o erro, nao tem como saber se o conserto funcionou.
3. **Verifique o basico primeiro:** Import errado? Arquivo salvo? Esta na pasta certa do terminal? Ambiente virtual ativado?
4. **Mude uma coisa por vez:** Se voce editar cinco arquivos ao mesmo tempo e o erro mudar, voce nao sabe qual alteracao causou o novo problema.

---

## 4. Qualidade de Codigo Universal

Independentemente da linguagem usada no seu ambiente de trabalho, adote estes 5 pilares:

| Pilar | Regra pratica para o dia a dia |
|---|---|
| **Tamanho de arquivo** | Mantenha arquivos abaixo de **250 a 300 linhas**. Passou disso, divida em modulos menores. |
| **Tamanho de funcao** | Idealmente ate **20 a 30 linhas**, com no maximo 2 niveis de `if`/`for` aninhados. |
| **Validacao na fronteira** | Nunca confie em dados vindos de usuario, formulario ou API externa sem validar tipo e limite primeiro. |
| **Testes automatizados** | Toda regra de negocio importante (calculo, permissao, vitoria, desconto) deve ter teste automatizado rapido. |
| **Linters e formatadores** | Use a ferramenta da equipe (`ruff` / `black` em Python; `eslint` / `prettier` em JS/TS) para formatar automatico ao salvar. |

---

## 5. Checklist Definitivo Antes de Cada Commit e Pull Request

Antes de rodar `git commit` ou pedir revisao para um colega senior, passe o olho nesta lista:

- [ ] Rodei os testes automatizados e todos passaram?
- [ ] Rodei o sistema de verdade (ex: `python main.py`) para validar o fluxo principal?
- [ ] Conferi `git status` para ter certeza de que nenhum banco local (`.db`), `.env` ou lixo entrou?
- [ ] Li o `git diff` inteiro e removi `print()`, `console.log()` e codigo comentado esquecido?
- [ ] Os nomes de classes, funcoes e variaveis estao claros, sem abreviacoes estranhas e no idioma padrao do projeto?
- [ ] Os imports estao organizados no topo e sem `import *`?
- [ ] Nenhuma funcao ficou gigante ou com varios `if` dentro de `if` sem necessidade?
- [ ] A mensagem de commit segue o padrao Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`)?

---

## 6. Proximos Desafios (Quando Terminar Este Projeto)

Quer continuar evoluindo usando a base limpa que voce acabou de criar? Tente implementar estas melhorias em branches novas (`feat/...`), sempre escrevendo testes para o dominio:

1. **Modo contra o Computador (Bot):** Crie uma classe `JogadorBot` no dominio que escolhe jogadas automaticas. Perceba como voce nao precisa tocar em uma linha do SQLite para fazer isso.
2. **Historico de Partidas:** Crie uma tabela no `RepositorioPlacar` registrando data/hora e vencedor de cada partida.
3. **Interface Web ou Terminal:** Crie `src/ui/terminal_jogo.py` usando a mesma classe `JogoDaVelha` de `src/dominio/jogo.py`.

Se voce conseguir fazer o desafio 3 sem editar uma unica linha de `src/dominio/jogo.py`, parabens: voce dominou o conceito de arquitetura limpa.
