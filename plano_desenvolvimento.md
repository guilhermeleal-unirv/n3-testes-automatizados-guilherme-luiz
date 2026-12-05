# Plano de Desenvolvimento — `CalculadoraEmprestimo`

- **Repositório GitHub**: https://github.com/guilhermeleal-unirv/n3-testes-automatizados-guilherme-luiz
- **Stack**: Python + FastAPI + Frontend Estático (HTML/CSS/JS)
- **Qualidade**: TDD (AAA), `pytest` + `pytest-cov` (`>= 90%` cobertura de ramos), 3 Mutantes Manuais, Análise Estática (`pylint`, `ruff`, `radon`), Relatório Técnico em PDF (4 a 6 páginas)

---

## Protocolo Obrigatório de Atualização do Plano

Sempre que uma **tarefa** ou **onda** for concluída, **antes de finalizar o commit**, atualize este arquivo seguindo o padrão:

1. **Marcar a caixa de seleção**: altere `- [ ]` para `- [x]`.
2. **Registrar o status e detalhes inline** (quando relevante): adicione ao final do item `— **Concluída** (por <Nome>, commit <hash curto> ou detalhe técnico importante)`.
3. **Atualizar a tabela [Registro de Execução das Ondas](#registro-de-execução-das-ondas)** no final deste documento com a onda/trilha, responsável, branch, status (`Em andamento` / `Concluída`), commit(s) e observações/evidências geradas.
4. **Incluir `plano_desenvolvimento.md` no mesmo commit** da entrega (ou em commit logo após) e enviar com `git push`.

---

## Mapa de Execução em Paralelo (Ondas)

```mermaid
flowchart TD
    O0["Onda 0: Setup, .venv e Git Remote"]

    O0 --> T1A["Onda 1A: Casos de Teste Caixa-Preta\n(EP + BVA em docs/casos_de_teste.md)"]
    O0 --> T1B["Onda 1B: Contratos de Domínio\n(models.py, exceptions.py, stub)"]
    O0 --> T1C["Onda 1C: Frontend Estático\n(index.html, styles.css, app.js)"]

    T1A --> T2A["Onda 2A: TDD Red — Testes RF01\n(tests/test_rf01_emprestimo.py)"]
    T1B --> T2A
    T1A --> T2B["Onda 2B: TDD Red — Testes RF02\n(tests/test_rf02_multa.py)"]
    T1B --> T2B

    T2A --> T3A["Onda 3A: TDD Green — RF01\n(validar_emprestimo)"]
    T2B --> T3B["Onda 3B: TDD Green — RF02\n(calcular_multa)"]
    T1B --> T3C["Onda 3C: API FastAPI + Testes API\n(schemas.py, app.py, test_api.py)"]
    T1C --> T3C

    T3A --> T4A["Onda 4A: Cobertura Linhas/Ramos >= 90%"]
    T3B --> T4A
    T3C --> T4A
    T4A --> T4B["Onda 4B: Análise Estática (Antes x Depois)\ne Refatoração"]

    T4B --> O5["Onda 5: Análise de Mutantes\n(3 mutantes, 1 por vez + reversão)"]

    O5 --> T6A["Onda 6A: Relatório Técnico HTML -> PDF\n(4 a 6 páginas + Parecer Pareto)"]
    O5 --> T6B["Onda 6B: Verificação Manual UI/API\n(uvicorn + navegador)"]

    T6A --> END["Entrega: Commit Final + git push origin main"]
    T6B --> END
```

> **Nota sobre commits Git e TDD**: Mesmo executando trilhas em paralelo, os commits no Git devem registrar claramente a sequência incremental do TDD (mínimo 5 commits exigidos; plano prevê 9 commits progressivos).

---

## Checklist de Tarefas por Onda

### Onda 0 — Setup do Projeto e Repositório Git *(Sequencial — Base)* — **CONCLUÍDA**
- [x] Inicializar repositório Git (`git init -b main`) e configurar `remote origin` para `https://github.com/guilhermeleal-unirv/n3-testes-automatizados-guilherme-luiz.git` — **Concluída**
- [x] Criar ambiente virtual Python (`.venv`) — **Concluída**
- [x] Criar `.gitignore`, `requirements.txt` (`fastapi`, `uvicorn[standard]`, `httpx`, `pytest`, `pytest-cov`, `pylint`, `ruff`, `radon`) e `pyproject.toml` — **Concluída**
- [x] Instalar dependências na `.venv` — **Concluída**
- [x] **Commit 1** (`chore: inicializa estrutura do projeto e configuracoes de qualidade`) — **Concluída** (`444a3ed` + `README.md` em `f2d95b3`)

---

### Onda 1 — Modelagem Caixa-Preta, Contratos e Frontend *(3 Trilhas em Paralelo)*

#### Trilha 1A — Documentação Caixa-Preta (`docs/casos_de_teste.md`)
- [x] Mapear todas as classes válidas e inválidas de **Partição de Equivalência** para RF01 (perfil, livros atuais, livros solicitados, pendências) — **Concluída** (classes CV-01..CV-07 / CI-01..CI-09, casos CT-01..CT-13)
- [x] Mapear todas as classes válidas e inválidas de **Partição de Equivalência** para RF02 (dias de atraso por faixa, perfil) — **Concluída** (classes CV-08..CV-12 / CI-10..CI-13, casos CT-20..CT-27)
- [x] Definir tabela de **Análise do Valor Limite (BVA)** para RF01 (Graduação: 2/3/4; Pós: 4/5/6; Professor: 9/10/11; entradas: -1/0/1) — **Concluída** (BVA-01..BVA-17)
- [x] Definir tabela de **Análise do Valor Limite (BVA)** para RF02 (dias: -1, 0, 3, 4, 10, 11, 34, 35 [teto exato R$ 150,00], 36) — **Concluída** (BVA-20..BVA-28; 34d → R$ 145,00, 35d → R$ 150,00, 36d → R$ 150,00)

#### Trilha 1B — Contratos de Domínio (`src/domain/`) — **CONCLUÍDA**
- [x] Criar `src/domain/models.py` com `PerfilUsuario(Enum)` (`GRADUACAO`, `POS_GRADUACAO`, `PROFESSOR`) e `ResultadoEmprestimo` — **Concluída** (por Guilherme)
- [x] Criar `src/domain/exceptions.py` com `RegraNegocioError`, `PendenciaFinanceiraError` e `LimiteLivrosExcedidoError` — **Concluída** (por Guilherme)
- [x] Criar esqueleto inicial de `src/domain/calculadora_emprestimo.py` com as assinaturas de `validar_emprestimo` e `calcular_multa` lançando `NotImplementedError` (para o ciclo TDD Red) — **Concluída** (por Guilherme)

#### Trilha 1C — Frontend Estático (`static/`) — **CONCLUÍDA**
- [x] Criar `static/index.html` com formulários para RF01 (Validador de Empréstimo) e RF02 (Calculadora de Multa) — **Concluída** (por Guilherme)
- [x] Criar `static/styles.css` com layout responsivo, claro e visual de status (aprovado / recusado / erro) — **Concluída** (por Guilherme)
- [x] Criar `static/app.js` integrando via `fetch` aos endpoints `POST /api/emprestimos/validar` e `POST /api/multas/calcular` — **Concluída** (por Guilherme)

---

### Onda 2 — TDD Fase RED: Testes Unitários Antes do Código *(2 Trilhas em Paralelo)*

#### Trilha 2A — Testes Unitários RF01 (`tests/test_rf01_emprestimo.py`) — **CONCLUÍDA**
- [x] Escrever testes no padrão **AAA (Arrange, Act, Assert)** para elegibilidade e prazos (Graduação 15d, Pós 30d, Professor 45d) — **Concluída** (por Guilherme)
- [x] Escrever testes AAA de valores limite (exatamente no limite vs. 1 acima do limite por perfil) — **Concluída** (por Guilherme)
- [x] Escrever testes AAA para bloqueio por pendência financeira/atraso (`PendenciaFinanceiraError`) — **Concluída** (por Guilherme)
- [x] Escrever testes AAA para bloqueio por limite excedido (`LimiteLivrosExcedidoError`) — **Concluída** (por Guilherme)
- [x] Escrever testes AAA para entradas inválidas (`ValueError`: perfil nulo/desconhecido, livros negativos, `livros_solicitados <= 0`, tipos inválidos) — **Concluída** (por Guilherme)
- [x] Rodar `pytest tests/test_rf01_emprestimo.py` e confirmar falha esperada (**Red**) — **Concluída** (38 testes coletados, 38 falhas esperadas por `NotImplementedError`)
- [x] **Commit 2** (`test(rf01): adiciona testes unitarios AAA para elegibilidade e prazo (Red)`) — **Concluída** (branch `test/onda2a-rf01-red`)

#### Trilha 2B — Testes Unitários RF02 (`tests/test_rf02_multa.py`)
- [x] Escrever testes AAA para isenção (0 e 3 dias → `Decimal("0.00")`) — **Concluída** (BVA-21, CT-20, BVA-22)
- [x] Escrever testes AAA para faixa de 4 a 10 dias (4 dias → `10.00`, 10 dias → `25.00`) — **Concluída** (BVA-23, CT-21, BVA-24)
- [x] Escrever testes AAA para faixa acima de 10 dias (11 dias → `30.00`, 34 dias → `145.00`) — **Concluída** (BVA-25, CT-22, BVA-26)
- [x] Escrever testes AAA para o teto máximo (35 dias → `150.00`, 36 dias → `150.00`, 100 dias → `150.00`) — **Concluída** (BVA-27, BVA-28, CT-23 e 100 dias)
- [x] Escrever testes AAA para entradas inválidas (`ValueError`: dias negativos, perfil nulo/desconhecido, tipos inválidos) — **Concluída** (BVA-20, CT-24..CT-27, `bool` rejeitado como inteiro)
- [x] Rodar `pytest tests/test_rf02_multa.py` e confirmar falha esperada (**Red**) — **Concluída** (25 casos falhando por `NotImplementedError`)
- [x] **Commit 3** (`test(rf02): adiciona testes unitarios AAA para calculo de multa e BVA (Red)`) — **Concluída** (branch `test/onda2b-rf02-red`)

---

### Onda 3 — TDD Fase GREEN + API FastAPI *(3 Trilhas em Paralelo)*

#### Trilha 3A — Implementação RF01 (`src/domain/calculadora_emprestimo.py`) — **CONCLUÍDA**
- [x] Implementar validações de entrada e `validar_emprestimo` — **Concluída** (por Guilherme)
- [x] Rodar `pytest tests/test_rf01_emprestimo.py` até 100% passar (**Green**) — **Concluída** (38/38 testes passando)
- [x] **Commit 4** (`feat(rf01): implementa validar_emprestimo na CalculadoraEmprestimo (Green)`) — **Concluída** (branch `feat/onda3ab-calculadora-green`)

#### Trilha 3B — Implementação RF02 (`src/domain/calculadora_emprestimo.py`) — **CONCLUÍDA**
- [x] Implementar `calcular_multa` com `Decimal`, faixas progressivas e teto de `R$ 150,00` — **Concluída** (por Guilherme)
- [x] Rodar `pytest tests/test_rf02_multa.py` até 100% passar (**Green**) — **Concluída** (63/63 testes passando: 38 RF01 + 25 RF02)
- [x] **Commit 5** (`feat(rf02): implementa calcular_multa com faixas progressivas e teto (Green)`) — **Concluída** (branch `feat/onda3ab-calculadora-green`)

#### Trilha 3C — Camada FastAPI e Testes de Integração (`src/api/` e `tests/test_api.py`) — **CONCLUÍDA**
- [x] Criar `src/api/schemas.py` com modelos Pydantic de entrada e saída — **Concluída**
- [x] Criar `src/api/app.py` com `POST /api/emprestimos/validar`, `POST /api/multas/calcular`, `GET /health` e serviço de arquivos estáticos (`/` e `/static`) — **Concluída**
- [x] Criar `tests/test_api.py` usando `TestClient` (sucesso, bloqueios de regra de negócio e erros de validação) — **Concluída** (21 casos de integração AAA)
- [x] Rodar `pytest` completo e confirmar todos os testes passando — **Concluída** (84/84 testes passando: 38 RF01 + 25 RF02 + 21 API)
- [x] **Commit 6** (`feat(api): adiciona API FastAPI, frontend estatico e testes de integracao`) — **Concluída** (`feat/trilha-a-api-e-mutantes`)

---

### Onda 4 — Cobertura de Código e Análise Estática *(Sequencial com Evidências)*

#### Trilha 4A — Cobertura de Instruções (Linhas) e Ramos (Decisões) — **CONCLUÍDA**
- [x] Executar `pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=html` — **Concluída** (por Guilherme)
- [x] Verificar se algum ramo não foi exercitado e criar testes complementares até atingir **>= 90% de cobertura de ramos** (meta: ~100% em `src/domain/`) — **Concluída** (**100,00%** de linhas [123/123] e **100,00%** de ramos [20/20] em `src/`)
- [x] Salvar evidências (saída de terminal + relatório HTML/print em `docs/evidencias/`) — **Concluída** (`docs/evidencias/cobertura_terminal.txt`)
- [x] **Commit 7** (`test: registra evidencias de cobertura de linhas e ramos 100%`) — **Concluída**

#### Trilha 4B — Análise Estática ("Antes x Depois") e Refatoração — **CONCLUÍDA**
- [x] Executar `pylint src tests`, `ruff check src tests` e `radon cc src -s` e salvar log **ANTES** em `docs/evidencias/analise_estatica_antes.txt` — **Concluída** (Pylint `9.29/10`, Ruff `2 erros E501`, Radon `A 1.69`)
- [x] Refatorar código-fonte e testes para corrigir todos os apontamentos (code smells, complexidade ciclomática, nomenclatura, docstrings) — **Concluída** (linhas longas quebradas e 15 docstrings adicionadas em `tests/test_rf01_emprestimo.py` e `tests/test_rf02_multa.py`)
- [x] Re-executar `pylint`, `ruff`, `radon` e `pytest` e salvar log **DEPOIS** em `docs/evidencias/analise_estatica_depois.txt` — **Concluída** (Pylint `10.00/10`, Ruff `0 erros`, Radon `A 1.69`, `84/84` passando)
- [x] **Commit 8** (`refactor: corrige apontamentos da analise estatica (pylint, ruff e radon)`) — **Concluída**

---

### Onda 5 — Análise de Mutantes *(Sequencial — 1 Mutante por Vez)* — **CONCLUÍDA**
- [x] **Mutante 1** (Operador relacional em RF01): alterar `total_livros > limite` → `total_livros >= limite`, rodar `pytest`, registrar resultado (`Morto`/`Sobrevivente`) e **reverter** — **Concluída** (**Morto**: 7 testes falharam, 77 passaram)
- [x] **Mutante 2** (Constante financeira em RF02): alterar `TETO_MULTA = Decimal("150.00")` → `Decimal("140.00")`, rodar `pytest`, registrar resultado (`Morto`/`Sobrevivente`) e **reverter** — **Concluída** (**Morto**: 8 testes falharam, 76 passaram)
- [x] **Mutante 3** (Fronteira de faixa em RF02): alterar `dias_atraso <= 3` → `dias_atraso < 3`, rodar `pytest`, registrar resultado (`Morto`/`Sobrevivente`) e **reverter** — **Concluída** (**Morto**: 2 testes falharam, 82 passaram)
- [x] Caso algum mutante sobreviva, adicionar teste para matá-lo e registrar o ajuste — **Concluída** (nenhum mutante sobreviveu; 3/3 mortos — 100%)
- [x] Confirmar `git diff` vazio (nenhuma mutação residual) e suíte 100% verde — **Concluída** (`git diff src/domain/` vazio; `84/84` testes passando)
- [x] Salvar evidências em `docs/evidencias/mutantes.md` — **Concluída**

---

### Onda 6 — Relatório Técnico PDF, Verificação E2E e Entrega *(2 Trilhas em Paralelo → Push)*

#### Trilha 6A — Relatório Técnico em PDF (4 a 6 páginas) — **CONCLUÍDA**
- [x] Redigir o **parecer técnico** (1 a 2 parágrafos) sobre por que 100% de cobertura não garante ausência de defeitos e como o Princípio de Pareto (80-20) orienta o esforço de testes — **Concluída** (por Guilherme)
- [x] Montar `docs/relatorio_tecnico.html` reunindo: — **Concluída** (por Guilherme)
  - Tabelas completas de Partição de Equivalência e BVA
  - Evidências da execução dos testes e cobertura de linhas/ramos (>= 90%)
  - Tabela de Análise de Mutação (3 mutantes)
  - Evidências "Antes x Depois" da Análise Estática
  - Parecer técnico final
- [x] Gerar `docs/relatorio_tecnico.pdf` e validar que possui **entre 4 e 6 páginas** bem formatadas — **Concluída** (`docs/relatorio_tecnico.pdf`, **5 páginas exatas**, 396 KB)

#### Trilha 6B — Verificação Manual (API + Frontend) — **CONCLUÍDA**
- [x] Subir servidor com `uvicorn src.api.app:app --reload` — **Concluída** (servidor `uvicorn src.api.app:app` validado em execução real)
- [x] Validar interface em `http://127.0.0.1:8000` (empréstimo aprovado, bloqueio por pendência, bloqueio por limite, cálculo de multa nas fronteiras 3, 4, 10, 11 e 35 dias) — **Concluída** (`/`, `/static/app.js`, `/static/styles.css`, `/health` e todos os cenários RF01/RF02 validados via HTTP)

#### Fechamento e Entrega — **CONCLUÍDA**
- [x] **Commit 9** (`docs: adiciona relatorio tecnico em PDF e evidencias de validacao`) — **Concluída**
- [x] Conferir histórico Git (`git log --oneline` com >= 5 commits TDD progressivos) e `git status` limpo — **Concluída** (15+ commits progressivos na `main`)
- [ ] Enviar para o GitHub (`git push -u origin main`) em `https://github.com/guilhermeleal-unirv/n3-testes-automatizados-guilherme-luiz`

---

## Registro de Execução das Ondas

| Onda / Trilha | Responsável | Branch | Status | Commit(s) | Observações / Detalhes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Onda 0** — Setup & Git | Guilherme | `main` | **Concluída** | `444a3ed`, `f2d95b3` | `.venv`, `requirements.txt`, `pyproject.toml`, `.gitignore`, `README.md` e push inicial |
| **Onda 1A** — Casos de Teste (EP/BVA) | Luiz Felipe | `docs/onda1a-casos-teste` | **Concluída** | `2d626c5` | `docs/casos_de_teste.md`: EP RF01 (CV-01..07/CI-01..09) e RF02 (CV-08..12/CI-10..13); BVA RF01 (limites 2/3/4, 4/5/6, 9/10/11 e entradas -1/0/1) e RF02 (-1, 0, 3, 4, 10, 11, 34, 35 [teto R$ 150,00], 36) |
| **Onda 1B** — Contratos de Domínio | Guilherme | `main` | **Concluída** | `c5338d5` | `src/domain/models.py`, `exceptions.py` e stub `calculadora_emprestimo.py` com `NotImplementedError` para TDD Red |
| **Onda 1C** — Frontend Estático | Guilherme | `main` | **Concluída** | `731312b` | `static/index.html`, `styles.css` e `app.js` integrados aos endpoints RF01 e RF02 |
| **Onda 2A** — TDD Red RF01 | Guilherme | `test/onda2a-rf01-red` | **Concluída** | `4598486` | `tests/test_rf01_emprestimo.py`: 38 casos AAA cobrindo EP (CT-01..13) e BVA (BVA-01..17), TDD Red validado |
| **Onda 2B** — TDD Red RF02 | Luiz Felipe | `test/onda2b-rf02-red` | **Concluída** | _commit da branch_ | `tests/test_rf02_multa.py`: 25 casos AAA cobrindo EP (CT-20..27) e BVA (BVA-20..28 + 100 dias), TDD Red validado (`NotImplementedError`) |
| **Onda 3A** — TDD Green RF01 | Guilherme | `feat/onda3ab-calculadora-green` | **Concluída** | `c8b8989` | `validar_emprestimo` implementado com 38/38 testes passando |
| **Onda 3B** — TDD Green RF02 | Guilherme | `feat/onda3ab-calculadora-green` | **Concluída** | _commit da branch_ | `calcular_multa` implementado com `Decimal` e teto R$ 150,00; suíte completa 63/63 passando |
| **Onda 3C** — API FastAPI + Testes API | Trilha A | `feat/trilha-a-api-e-mutantes` | **Concluída** | `2104d09` | `src/api/schemas.py`, `src/api/app.py` e `tests/test_api.py` (21 testes; suíte 84/84 verde; ruff e pylint 10/10) |
| **Onda 4A/4B** — Cobertura & Estática | Guilherme | `main` | **Concluída** | `4e776a6`, `9d0023a` | Cobertura 100% linhas (123/123) e 100% ramos (20/20); Pylint `9.29/10` → `10.00/10`, Ruff `2` → `0` erros, Radon `A (1.69)` |
| **Onda 5** — Análise de Mutantes | Trilha A | `feat/trilha-a-api-e-mutantes` | **Concluída** | `f91209b` | `docs/evidencias/mutantes.md`: 3/3 mutantes mortos (100%), reversões verificadas, `git diff src/domain/` vazio e 84/84 verde |
| **Onda 6A** — Relatório Técnico PDF | Guilherme | `main` | **Concluída** | _commit final_ | `docs/relatorio_tecnico.html` e `docs/relatorio_tecnico.pdf` (5 páginas exatas) com tabelas EP/BVA, cobertura 100%, 3 mutantes, análise estática Antes x Depois e parecer técnico Pareto 80-20 |
| **Onda 6B** — Validação E2E (API + Frontend) | Trilha A | `feat/trilha-a-api-e-mutantes` | **Concluída** | _próximo commit_ | Servidor `uvicorn src.api.app:app` validado em HTTP real: `/`, `/static/*`, `/health`, aprovado, pendência (400), limite (400) e multas (3, 4, 10, 11, 35 dias) |
