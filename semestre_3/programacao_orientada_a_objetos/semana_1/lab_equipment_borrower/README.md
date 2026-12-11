<div align="center">
  <h1>Lab Equipment Borrower</h1>
  <p>
    <em>Technical Asset Custody &amp; Loan Guardrail Engine — Applied OOP (UNIVESP · COM230)</em><br>
    <em>Motor de Custódia e Travas de Empréstimo de Ativos Técnicos — POO Aplicada (UNIVESP · COM230)</em>
  </p>
  <p>
    <a href="https://docs.python.org/3/"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
    <a href="https://docs.python.org/3/library/unittest.html"><img src="https://img.shields.io/badge/unittest-00B86B?style=for-the-badge&logo=python&logoColor=white" alt="unittest" /></a>
    <a href="https://git-scm.com/doc"><img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git" /></a>
    <a href="https://docs.github.com/"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
    <a href="https://gemini.google.com/"><img src="https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" /></a>
    <a href="https://antigravity.google/"><img src="https://img.shields.io/badge/Antigravity-00B86B?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Antigravity" /></a>
    <a href="https://johnathanpereira.com.br/"><img src="https://img.shields.io/badge/Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  </p>
  <p>
    <a href="#english">English</a> | <a href="#portuguese">Português</a>
  </p>
</div>

---

<div id="english"></div>

## Engineering Snapshot

| 01 / Operational Problem | 02 / Applied Theory | 03 / Verification &amp; Craft |
| :--- | :--- | :--- |
| Eliminate invalid lab checkouts (double-lending, blank inputs, or issuing damaged/maintenance equipment). | Turn weekly **UNIVESP · COM230** OOP theory into runtime invariants (`@property` guards, validated setters, explicit exceptions). | `6` automated `unittest` cases + deterministic `--demo` CLI (`stdlib` only), synced with [johnathanpereira.com.br](https://johnathanpereira.com.br/). |

## Problem &amp; Applied Theory

> Rather than treating weekly coursework as isolated classroom exercises, this project uses **UNIVESP · COM230** (Object-Oriented Programming) as the theoretical foundation to solve a concrete operational problem: **enforcing reliable custody of shared technical equipment**. Instead of exposing mutable fields, `Equipment` and `LoanRegistry` guard every state transition at runtime and prove behavior through automated tests.

## Architecture & Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `models.py` | Domain entities, `@property` read-only guards, condition validation, and registry index | `VALID_CONDITIONS`, `Equipment`, `LoanRegistry` |
| `cli.py` | Non-interactive `--demo` showcase and manual interactive operator menu | `build_sample_registry()`, `run_demo()`, `run_interactive()`, `main()` |
| `tests/test_lab_equipment_borrower.py` | Automated verification of encapsulation, invalid states, and registry queries | `TestLabEquipmentBorrower` (`6` test methods) |

<details>
<summary><strong>Tech X-Ray — Class &amp; Relationship Diagram (Mermaid)</strong></summary>

```mermaid
classDiagram
    class LoanRegistry {
        -_items: dict~str, Equipment~
        +register(equipment) None
        +get(asset_code) Equipment
        +borrow(asset_code, borrower) Equipment
        +return_equipment(asset_code, new_condition) Equipment
        +list_available() list~Equipment~
        +list_borrowed() list~Equipment~
        +list_all() list~Equipment~
    }
    class Equipment {
        -_asset_code: str
        -_name: str
        -_category: str
        -_condition: str
        -_available: bool
        -_borrower: str | None
        +asset_code: str
        +condition: str
        +available: bool
        +borrower: str | None
        +checkout(borrower) None
        +return_item(new_condition) None
        +summary() str
    }
    LoanRegistry "1" --> "*" Equipment : manages
```

</details>

## Asset Lifecycle State Machine

```mermaid
stateDiagram-v2
    [*] --> Available : Equipment(..., condition="ok")
    Available --> Borrowed : checkout(borrower)
    Borrowed --> Available : return_item("ok")
    Borrowed --> Maintenance : return_item("maintenance")
    Borrowed --> Damaged : return_item("damaged")
    Maintenance --> Available : condition = "ok"
    Damaged --> Available : condition = "ok"
```

## Domain Contract & Expected Exceptions

| Operation | Precondition | State Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `Equipment(code, name, cat, condition)` | Non-empty strings; `condition` in `("ok", "maintenance", "damaged")` | Initializes `_available = True`, `_borrower = None` | `ValueError` on empty field or invalid condition |
| `item.asset_code = "..."` | Read-only `@property` | No mutation allowed | `AttributeError` raised by Python descriptor |
| `registry.register(equipment)` | Unique `asset_code` | Stores item in `_items` | `ValueError` on duplicate `asset_code` |
| `registry.borrow(code, borrower)` | Item exists, `available == True`, `condition == "ok"`, non-empty `borrower` | Sets `_available = False`, `_borrower` | `KeyError` if missing; `ValueError` otherwise |
| `registry.return_equipment(code, cond)` | Item exists and `available == False` | Clears `_borrower`, sets `_available = True`, updates `condition` if provided | `KeyError` if missing; `ValueError` if not borrowed or invalid `cond` |

## How to Run (Local Deploy)

```powershell
# Run deterministic demonstration of valid and blocked transitions
python cli.py --demo

# Run interactive operator menu
python cli.py

# Execute the full unittest suite
python -m unittest discover -s tests -v
```

```python
from models import Equipment, LoanRegistry

registry = LoanRegistry()
registry.register(Equipment("LAB-001", "Oscilloscope DS1054Z", "Electronics"))
item = registry.borrow("LAB-001", "Ana Silva")
print(item.summary())
```

<details>
<summary><strong>Verified Local Output (`--demo` + 6/6 tests passing)</strong></summary>

```text
Ran 6 tests in 0.001s — OK

=== Lab Equipment Borrower (Demo) ===
[LAB-001] Oscilloscope DS1054Z (Electronics) | condition=ok | borrowed by Ana Silva
Blocked as expected: Equipment 'LAB-001' is already borrowed by Ana Silva.
Blocked as expected: Equipment 'LAB-003' cannot be borrowed while condition is 'maintenance'.
[LAB-001] Oscilloscope DS1054Z (Electronics) | condition=ok | available
```

</details>

> [!NOTE]
> **Scope &amp; Production Evolution:** State is intentionally kept in memory (`dict[str, Equipment]`) to keep the domain layer decoupled and free of external database dependencies. Because business invariants live inside `Equipment` and `LoanRegistry`, adding JSON/SQLite/PostgreSQL persistence or an append-only audit log requires zero changes to core validation rules.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Eliminar empréstimos inválidos em laboratório (duplicidade, campos vazios ou saída de itens danificados/em manutenção). | Converter a teoria semanal de POO (**UNIVESP · COM230**) em invariantes reais (`@property`, setters validados e exceções explícitas). | `6` testes `unittest` + CLI `--demo` determinística (apenas `stdlib`), alinhados ao portfólio [johnathanpereira.com.br](https://johnathanpereira.com.br/). |

## Problema Real e Base Teórica

> Em vez de tratar os tópicos semanais da graduação como exercícios isolados de sala de aula, este projeto usa a disciplina **UNIVESP · COM230** (Programação Orientada a Objetos) como alicerce teórico para resolver um problema operacional concreto: **garantir custódia confiável de equipamentos técnicos compartilhados**. Sem expor atributos mutáveis, `Equipment` e `LoanRegistry` protegem cada transição de estado e comprovam as regras via testes automatizados.

## Arquitetura & Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `models.py` | Entidades de domínio, `@property` somente leitura, validação de condição e índice de registro | `VALID_CONDITIONS`, `Equipment`, `LoanRegistry` |
| `cli.py` | Demonstração não interativa `--demo` e menu interativo para operação manual | `build_sample_registry()`, `run_demo()`, `run_interactive()`, `main()` |
| `tests/test_lab_equipment_borrower.py` | Verificação automatizada de encapsulamento, estados inválidos e consultas | `TestLabEquipmentBorrower` (`6` métodos de teste) |

<details>
<summary><strong>Raio-X Técnico — Diagrama de Classes (Mermaid)</strong></summary>

```mermaid
classDiagram
    class LoanRegistry {
        -_items: dict~str, Equipment~
        +register(equipment) None
        +get(asset_code) Equipment
        +borrow(asset_code, borrower) Equipment
        +return_equipment(asset_code, new_condition) Equipment
        +list_available() list~Equipment~
        +list_borrowed() list~Equipment~
        +list_all() list~Equipment~
    }
    class Equipment {
        -_asset_code: str
        -_name: str
        -_category: str
        -_condition: str
        -_available: bool
        -_borrower: str | None
        +asset_code: str
        +condition: str
        +available: bool
        +borrower: str | None
        +checkout(borrower) None
        +return_item(new_condition) None
        +summary() str
    }
    LoanRegistry "1" --> "*" Equipment : gerencia
```

</details>

## Máquina de Estados do Ativo

```mermaid
stateDiagram-v2
    [*] --> Disponivel : Equipment(..., condition="ok")
    Disponivel --> Emprestado : checkout(borrower)
    Emprestado --> Disponivel : return_item("ok")
    Emprestado --> Manutencao : return_item("maintenance")
    Emprestado --> Danificado : return_item("damaged")
    Manutencao --> Disponivel : condition = "ok"
    Danificado --> Disponivel : condition = "ok"
```

## Contrato de Domínio e Exceções Esperadas

| Operação | Pré-condição | Efeito no Estado | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `Equipment(code, name, cat, condition)` | Strings não vazias; `condition` em `("ok", "maintenance", "damaged")` | Inicializa `_available = True`, `_borrower = None` | `ValueError` em campo vazio ou condição inválida |
| `item.asset_code = "..."` | `@property` somente leitura | Nenhuma mutação permitida | `AttributeError` nativo do descritor Python |
| `registry.register(equipment)` | `asset_code` único | Registra o ativo em `_items` | `ValueError` em `asset_code` duplicado |
| `registry.borrow(code, borrower)` | Item existe, `available == True`, `condition == "ok"`, `borrower` não vazio | Define `_available = False`, `_borrower` | `KeyError` se ausente; `ValueError` nos bloqueios |
| `registry.return_equipment(code, cond)` | Item existe e `available == False` | Limpa `_borrower`, restaura `_available = True` e atualiza `condition` se informada | `KeyError` se ausente; `ValueError` se não emprestado ou `cond` inválida |

## Como Executar (Deploy Local)

```powershell
# Demonstração determinística de fluxos válidos e bloqueios esperados
python cli.py --demo

# Menu interativo para prática manual
python cli.py

# Execução completa da suíte unittest
python -m unittest discover -s tests -v
```

```python
from models import Equipment, LoanRegistry

registry = LoanRegistry()
registry.register(Equipment("LAB-001", "Oscilloscope DS1054Z", "Electronics"))
item = registry.borrow("LAB-001", "Ana Silva")
print(item.summary())
```

<details>
<summary><strong>Saída Local Verificada (`--demo` + 6/6 testes passando)</strong></summary>

```text
Ran 6 tests in 0.001s — OK

=== Lab Equipment Borrower (Demo) ===
[LAB-001] Oscilloscope DS1054Z (Electronics) | condition=ok | borrowed by Ana Silva
Blocked as expected: Equipment 'LAB-001' is already borrowed by Ana Silva.
Blocked as expected: Equipment 'LAB-003' cannot be borrowed while condition is 'maintenance'.
[LAB-001] Oscilloscope DS1054Z (Electronics) | condition=ok | available
```

</details>

> [!NOTE]
> **Escopo e Evolução para Produção:** O estado é mantido intencionalmente em memória (`dict[str, Equipment]`) para preservar a camada de domínio desacoplada e sem dependências externas. Como as regras de negócio já ficam isoladas em `Equipment` e `LoanRegistry`, evoluir para persistência (JSON/SQLite/PostgreSQL) ou trilha de auditoria exige zero alteração nas travas principais.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return to UNIVESP Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
