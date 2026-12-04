# `CalculadoraEmprestimo` — Biblioteca Universitária (N3 Testes Automatizados)

Módulo de regras de negócio em **Python** desenvolvido com **TDD (Red → Green → Refactor)**, exposto via **FastAPI** com frontend estático (**HTML/CSS/JS**), acompanhado de suíte de testes automatizados (padrão **AAA**), cobertura de linhas e ramos (**>= 90%**), análise de mutantes, análise estática ("antes x depois") e relatório técnico em PDF.

- **Repositório**: https://github.com/guilhermeleal-unirv/n3-testes-automatizados-guilherme-luiz
- **Especificação completa**: [`requisitos.txt`](requisitos.txt)
- **Plano de execução e checklist por ondas**: [`plano_desenvolvimento.md`](plano_desenvolvimento.md)

---

## 1. Guia Rápido de Setup (Clone e Dependências)

### Pré-requisitos
- **Python 3.11+** (testado em Python 3.14)
- **Git 2.40+**

### Passo a passo (Windows PowerShell)

```powershell
# 1. Clonar o repositório
git clone https://github.com/guilhermeleal-unirv/n3-testes-automatizados-guilherme-luiz.git
cd n3-testes-automatizados-guilherme-luiz

# 2. Criar o ambiente virtual (.venv)
python -m venv .venv

# 3. Instalar todas as dependências do projeto
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 4. Validar ferramentas instaladas
.\.venv\Scripts\python.exe -m pytest --version
.\.venv\Scripts\python.exe -m ruff --version
.\.venv\Scripts\python.exe -m pylint --version
```

### Passo a passo (Linux / macOS)

```bash
git clone https://github.com/guilhermeleal-unirv/n3-testes-automatizados-guilherme-luiz.git
cd n3-testes-automatizados-guilherme-luiz

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 2. Instruções para Agentes (Antigravity) e Colaboração em Dupla

> **Leia antes de alterar qualquer arquivo:**
> 1. Leia [`requisitos.txt`](requisitos.txt) e [`plano_desenvolvimento.md`](plano_desenvolvimento.md) por completo antes de iniciar sua trilha.
> 2. Sempre faça `git pull origin main` antes de criar sua branch ou iniciar uma nova onda.
> 3. **Respeite estritamente o TDD**: para `CalculadoraEmprestimo`, escreva os testes unitários no padrão **AAA (Arrange, Act, Assert)** **antes** do código de produção, faça um commit da fase **Red** e só depois implemente o código e faça o commit da fase **Green**.
> 4. **Commits progressivos e atualização do plano (obrigatório)**: o trabalho exige histórico Git com **no mínimo 5 commits progressivos** (o plano prevê 9 commits). **Após concluir cada tarefa ou onda**, você **DEVE**:
>    - Marcar cada item concluído de `[ ]` para `[x]` em [`plano_desenvolvimento.md`](plano_desenvolvimento.md), adicionando `— **Concluída**` e eventuais detalhes técnicos relevantes (ex.: cobertura atingida, decisões adotadas, evidências geradas);
>    - Atualizar a tabela **Registro de Execução das Ondas** no final de [`plano_desenvolvimento.md`](plano_desenvolvimento.md) com o responsável, branch, status (`Concluída`), hash do commit e observações;
>    - Incluir `plano_desenvolvimento.md` no commit correspondente e enviar com `git push`.
> 5. **Nunca commite código com mutantes ativos**: na Onda 5, aplique 1 mutante por vez, registre o resultado em `docs/evidencias/mutantes.md` e **reverta o arquivo de produção imediatamente** antes de passar ao próximo mutante.

### Como dividir as ondas em paralelo (sem conflitos)

Use branches curtas por trilha a partir de `main` e integre ao final de cada onda:

| Onda | Trilha | Arquivos sob responsabilidade | Branch sugerida |
| :--- | :--- | :--- | :--- |
| **Onda 1** | 1A — Casos de Teste Caixa-Preta | `docs/casos_de_teste.md` | `docs/onda1a-casos-teste` |
| **Onda 1** | 1B — Contratos de Domínio | `src/domain/models.py`, `exceptions.py`, `calculadora_emprestimo.py` (stub) | `feat/onda1b-contratos` |
| **Onda 1** | 1C — Frontend Estático | `static/index.html`, `static/styles.css`, `static/app.js` | `feat/onda1c-frontend` |
| **Onda 2** | 2A — Testes TDD Red (RF01) | `tests/test_rf01_emprestimo.py` | `test/onda2a-rf01-red` |
| **Onda 2** | 2B — Testes TDD Red (RF02) | `tests/test_rf02_multa.py` | `test/onda2b-rf02-red` |
| **Onda 3** | 3A — TDD Green (RF01) | `src/domain/calculadora_emprestimo.py` (`validar_emprestimo`) | `feat/onda3a-rf01-green` |
| **Onda 3** | 3B — TDD Green (RF02) | `src/domain/calculadora_emprestimo.py` (`calcular_multa`) | `feat/onda3b-rf02-green` |
| **Onda 3** | 3C — API FastAPI + Testes API | `src/api/schemas.py`, `src/api/app.py`, `tests/test_api.py` | `feat/onda3c-api-fastapi` |
| **Onda 4** | 4A/4B — Cobertura e Análise Estática | `tests/`, `src/`, `docs/evidencias/` | `refactor/onda4-qualidade` |
| **Onda 5** | Mutantes (1 por vez + reversão) | `docs/evidencias/mutantes.md` (+ testes se algum sobreviver) | `docs/onda5-mutantes` |
| **Onda 6** | 6A/6B — Relatório PDF e Validação E2E | `docs/relatorio_tecnico.html`, `docs/relatorio_tecnico.pdf` | `docs/onda6-relatorio-pdf` |

> **Dica**: Na Onda 3, combine antes quem implementa `validar_emprestimo` (3A) e quem implementa `calcular_multa` (3B), pois ambos editam `src/domain/calculadora_emprestimo.py` (ou faça 3A → merge → 3B enquanto o outro executa a 3C em paralelo).

---

## 3. Padrão de Commits Progressivos

Adote **Conventional Commits** para deixar o histórico do TDD claro para avaliação:

- `chore:` configuração de ambiente, dependências ou estrutura base
- `docs:` casos de teste caixa-preta, evidências, README ou relatório técnico
- `test(rf01):` / `test(rf02):` criação de testes unitários AAA (indicar `(Red)` na fase inicial)
- `feat(rf01):` / `feat(rf02):` implementação das regras de negócio (indicar `(Green)` quando fizer os testes passarem)
- `feat(api):` endpoints FastAPI e frontend estático
- `refactor:` correções de apontamentos da análise estática (`pylint`, `ruff`, `radon`)

Exemplo de ciclo de commit para cada tarefa:

```powershell
# 1. Atualizar o checklist em plano_desenvolvimento.md marcando [x]
# 2. Verificar arquivos alterados
git status

# 3. Adicionar e commitar com mensagem descritiva
git add <arquivos> plano_desenvolvimento.md
git commit -m "test(rf01): adiciona testes unitarios AAA para elegibilidade e prazo (Red)"

# 4. Enviar para o repositório remoto
git push -u origin <sua-branch>
```

---

## 4. Contrato da API e Regras de Domínio

### Domínio (`src/domain/`) — Python Puro
- **`PerfilUsuario(Enum)`**: `GRADUACAO` (máx. 3 livros, prazo 15d), `POS_GRADUACAO` (máx. 5 livros, prazo 30d), `PROFESSOR` (máx. 10 livros, prazo 45d).
- **Exceções**:
  - Entradas inválidas (perfil nulo/desconhecido, dias `< 0`, `livros_atuais < 0`, `livros_solicitados <= 0`, tipos inválidos): `ValueError`.
  - Pendência financeira/atraso: `PendenciaFinanceiraError(RegraNegocioError)`.
  - Limite de livros excedido: `LimiteLivrosExcedidoError(RegraNegocioError)`.
- **Multas (RF02)** usando `decimal.Decimal`:
  - `0..3` dias: `R$ 0,00`
  - `4..10` dias: `dias * R$ 2,50`
  - `> 10` dias: `10 * R$ 2,50 + (dias - 10) * R$ 5,00`
  - Teto máximo: `R$ 150,00` (atingido exatamente aos **35 dias**)

### Endpoints FastAPI (`src/api/app.py`)
- `GET /` — Serve o frontend estático (`static/index.html`)
- `GET /health` — Healthcheck da aplicação
- `POST /api/emprestimos/validar` — Valida elegibilidade e retorna prazo de devolução
- `POST /api/multas/calcular` — Calcula multa por atraso

---

## 5. Comandos Úteis de Execução e Qualidade

```powershell
# Rodar todos os testes unitários e de integração
.\.venv\Scripts\python.exe -m pytest -v

# Rodar cobertura de linhas e ramos (meta >= 90% de ramos)
.\.venv\Scripts\python.exe -m pytest -v --cov=src --cov-branch --cov-report=term-missing --cov-report=html

# Rodar análise estática
.\.venv\Scripts\python.exe -m ruff check src tests
.\.venv\Scripts\python.exe -m pylint src tests
.\.venv\Scripts\python.exe -m radon cc src -s

# Subir servidor FastAPI + Frontend Estático (após Onda 3C)
.\.venv\Scripts\python.exe -m uvicorn src.api.app:app --reload
# Acessar em: http://127.0.0.1:8000 (Swagger em http://127.0.0.1:8000/docs)
```

---

## 6. Critérios de Aceite Final (Entrega)

- [ ] Repositório Git com `.git` intacto e **>= 5 commits progressivos** demonstrando TDD
- [ ] Todos os testes unitários no padrão **AAA** passando
- [ ] Cobertura de linhas e **cobertura de ramos >= 90%**
- [ ] 3 mutantes manuais testados, documentados e **revertidos**
- [ ] Análise estática executada **antes e depois** da refatoração
- [ ] Relatório Técnico em PDF (`docs/relatorio_tecnico.pdf`) de **4 a 6 páginas** completo
