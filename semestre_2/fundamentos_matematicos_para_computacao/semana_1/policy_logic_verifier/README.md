<div align="center">
  <h1>Policy Logic Verifier</h1>
  <p>
    <em>Propositional Logic, Deduction &amp; Finite-Domain Quantifier Verifier | UNIVESP - COM150</em><br>
    <em>Verificador de Lógica Proposicional, Dedução e Quantificadores | UNIVESP - COM150</em>
  </p>
  <p>
    <a href="https://docs.python.org/3/"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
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
| Prevent redundant always-true guards, unreachable dead rules, and flawed access-control deductions before production. | Apply **UNIVESP - COM150** propositional logic (Gersting Sec. 1.1), equivalence and deduction rules (Table 1.14), and finite-domain quantifiers (Sec. 1.3). | Pure Python `stdlib` CLI with `unittest` suite (`7/7` passing, incl. README hygiene), `--json`, and UTF-8 `--output` export. |

## Problem &amp; Applied Theory

> Translating **UNIVESP - COM150** (Mathematical Foundations for Computing) into practical policy engineering, Policy Logic Verifier parses well-formed formulas (`fbf`), generates complete $2^n$ truth tables, checks logical equivalences (De Morgan, Implication, Contrapositive, Double Negation), validates formal arguments with explicit counterexamples, and evaluates universal/existential quantifiers over finite service inventories.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `logic_engine.py` | Tokenizer, recursive-descent parser, evaluator, truth tables, equivalences, deductions, and quantifiers | `tokenize, parse_formula, truth_table, are_equivalent, verify_argument, check_universal, check_existential` |
| `verifier.py` | Built-in 6-case backend policy suite, finite-domain service audit, and CLI (`--formula`, `--equiv`, `--json`, `--output`) | `DEFAULT_POLICY_CASES, DEFAULT_SERVICES, run_default_suite, format_report, main` |
| `tests/test_verifier.py` | Automated tests for syntax errors, $2^3 = 8$ rows, Table 1.14 rules, deductions, quantifiers, CLI, and README hygiene | `TestPolicyLogicVerifier` |

<details>
<summary><strong>Tech X-Ray: Execution Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Input["Formula / Policy Case"] --> Parse["tokenize() + _Parser"]
    Parse --> Eval["truth_table / are_equivalent / verify_argument"]
    Eval --> Out["Terminal / JSON / UTF-8 File"]
```

</details>

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `parse_formula(formula)` | Non-empty valid `fbf` | Returns AST respecting precedence (`NOT`, `AND`, `OR`, `IMPLIES`, `IFF`) | Raises `ValueError` on empty or malformed syntax |
| `are_equivalent(a, b)` | Two valid formulas | Checks `A <-> B` across combined variables | Returns explicit counterexample valuation when false |
| `verify_argument(premises, conclusion)` | At least 1 premise | Verifies whether `(H1 & ... & Hk) -> C` is a tautology | Returns counterexample exposing invalid converse/gaps |
| `check_universal / check_existential` | Finite sequence + predicate | Evaluates `forall x` and `exists x` | Returns counterexample or witness item |

## How to Run (Local Deploy)

```powershell
python -m unittest discover -s tests -v
python verifier.py
python verifier.py --formula "(auth & active) -> !blocked"
python verifier.py --equiv "!(mfa | sso)" "(!mfa & !sso)"
python verifier.py --json
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
=== Policy Logic Verifier (COM150 Propositional & Predicate Logic) ===
Cases: 6 | Domain services: 3

  case_01_tautology_guard      | TAUTOLOGY     | rows=2 | Redundant always-true access guard
  case_02_contradiction_rule   | CONTRADICTION | rows=2 | Unreachable dead guest condition
  case_03_three_var_access     | CONTINGENT    | rows=8 | Three-variable access rule (2^3 = 8 rows)
  case_04_demorgan_equiv       | EQUIVALENT    | De Morgan equivalence for disabled MFA/SSO
  case_05_modus_ponens_valid   | VALID         | Valid Modus Ponens production deploy rule
  case_06_policy_gap_invalid   | INVALID {'access': True, 'paid': False} | Invalid converse fallacy exposing policy gap

Quantifier Checks (Finite Service Domain):
  forall x, tls_enabled(x)     = True (counterexample=None)
  forall x, backup_verified(x) = False (counterexample=billing_api)
  exists x, !backup_verified(x)= True (witness=billing_api)
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Zero external dependencies (Python standard library only). Built as an applied academic engineering lab for `UNIVESP - COM150` without claiming unverified commercial experience.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Evitar regras redundantes sempre verdadeiras, condições mortas inalcançáveis e falhas lógicas em controle de acesso antes de produção. | Aplica **UNIVESP - COM150**: lógica proposicional (Gersting Seç. 1.1), equivalências e dedução (Tabela 1.14) e quantificadores em domínio finito (Seç. 1.3). | CLI em Python puro (`stdlib`) com suíte `unittest` (`7/7` aprovados, incl. higiene do README), `--json` e exportação UTF-8 via `--output`. |

## Problema Real e Base Teórica

> Convertendo **UNIVESP - COM150** (Fundamentos Matemáticos para Computação) em verificação prática de políticas, o Policy Logic Verifier analisa fórmulas bem-formadas (`fbf`), gera tabelas-verdade completas com $2^n$ linhas, testa equivalências lógicas (De Morgan, Implicação, Contrapositiva e Dupla Negação), valida deduções com contraexemplo explícito e avalia quantificadores universal e existencial em um inventário finito de serviços.

## Arquitetura e Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `logic_engine.py` | Tokenizador, parser recursivo, avaliador, tabelas-verdade, equivalências, deduções e quantificadores | `tokenize, parse_formula, truth_table, are_equivalent, verify_argument, check_universal, check_existential` |
| `verifier.py` | Suíte interna com 6 casos de política de back-end, auditoria finita de serviços e CLI (`--formula`, `--equiv`, `--json`, `--output`) | `DEFAULT_POLICY_CASES, DEFAULT_SERVICES, run_default_suite, format_report, main` |
| `tests/test_verifier.py` | Testes automatizados para erros de sintaxe, $2^3 = 8$ linhas, regras da Tabela 1.14, deduções, quantificadores, CLI e higiene do README | `TestPolicyLogicVerifier` |

<details>
<summary><strong>Raio-X Técnico: Fluxo de Execução (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Input["Fórmula / Caso de Política"] --> Parse["tokenize() + _Parser"]
    Parse --> Eval["truth_table / are_equivalent / verify_argument"]
    Eval --> Out["Terminal / JSON / Arquivo UTF-8"]
```

</details>

## Contrato de Domínio e Travas de Segurança

| Operação / Regra | Pré-condição | Efeito | Trava |
| :--- | :--- | :--- | :--- |
| `parse_formula(formula)` | `fbf` não vazia e válida | Retorna árvore sintática respeitando precedência (`NOT`, `AND`, `OR`, `IMPLIES`, `IFF`) | Dispara `ValueError` em sintaxe vazia ou inválida |
| `are_equivalent(a, b)` | Duas fórmulas válidas | Testa `A <-> B` sobre todas as variáveis combinadas | Devolve contraexemplo explícito quando falso |
| `verify_argument(premises, conclusion)` | Pelo menos 1 premissa | Verifica se `(H1 & ... & Hk) -> C` é tautologia | Expõe contraexemplo em falácias como recíproca inválida |
| `check_universal / check_existential` | Sequência finita + predicado | Avalia `para todo x` e `existe x` | Devolve contraexemplo ou testemunha |

## Como Executar (Deploy Local)

```powershell
python -m unittest discover -s tests -v
python verifier.py
python verifier.py --formula "(auth & active) -> !blocked"
python verifier.py --equiv "!(mfa | sso)" "(!mfa & !sso)"
python verifier.py --json
```

<details>
<summary><strong>Saída Local Verificada</strong></summary>

```text
=== Policy Logic Verifier (COM150 Propositional & Predicate Logic) ===
Cases: 6 | Domain services: 3

  case_01_tautology_guard      | TAUTOLOGY     | rows=2 | Redundant always-true access guard
  case_02_contradiction_rule   | CONTRADICTION | rows=2 | Unreachable dead guest condition
  case_03_three_var_access     | CONTINGENT    | rows=8 | Three-variable access rule (2^3 = 8 rows)
  case_04_demorgan_equiv       | EQUIVALENT    | De Morgan equivalence for disabled MFA/SSO
  case_05_modus_ponens_valid   | VALID         | Valid Modus Ponens production deploy rule
  case_06_policy_gap_invalid   | INVALID {'access': True, 'paid': False} | Invalid converse fallacy exposing policy gap

Quantifier Checks (Finite Service Domain):
  forall x, tls_enabled(x)     = True (counterexample=None)
  forall x, backup_verified(x) = False (counterexample=billing_api)
  exists x, !backup_verified(x)= True (witness=billing_api)
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Zero dependências externas (somente biblioteca padrão do Python). Construído como laboratório aplicado para `UNIVESP - COM150`, sem inventar experiência comercial.

<br/>

<div align="center">
  <a href="../../../../README.md"><img src="https://img.shields.io/badge/Back%20to%20Repository-7A1C24?style=for-the-badge&logo=github&logoColor=white" alt="Back to Repository" /></a>
</div>
