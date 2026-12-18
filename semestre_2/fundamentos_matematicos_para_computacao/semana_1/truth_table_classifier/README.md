<div align="center">
  <h1>Truth Table Classifier</h1>
  <p>
    <em>Automated Propositional Logic Parser, 2<sup>n</sup> Truth Table Generator &amp; Semantic Classifier — Applied Discrete Math (UNIVESP · COM150)</em><br>
    <em>Parser de Lógica Proposicional, Gerador de Tabelas-Verdade 2<sup>n</sup> e Classificador Semântico — Matemática Discreta Aplicada (UNIVESP · COM150)</em>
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
| Eliminate manual truth-table errors in complex boolean conditions and verify whether expressions are always true, always false, or contingent. | Apply **UNIVESP · COM150** well-formed formulas (FBF), operator precedence (`NOT > AND > OR > IMPLIES > IFF`), and 2<sup>n</sup> valuations. | Pure Python `stdlib` recursive-descent parser and CLI with `unittest` suite (7/7 passing) and `--json` / Markdown export. |

## Problem &amp; Applied Theory

> Translating **UNIVESP · COM150** (Mathematical Foundations for Computing) into deterministic software engineering, Truth Table Classifier parses propositional formulas into an AST, evaluates all 2<sup>n</sup> boolean combinations, and classifies each expression as `TAUTOLOGY`, `CONTRADICTION`, or `CONTINGENCY`.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `logic_parser.py` | Tokenizer, recursive-descent FBF parser, AST nodes, and boolean evaluator | `tokenize, parse_formula, extract_variables, evaluate` |
| `classifier.py` | 2<sup>n</sup> valuation generator, semantic classifier, and Terminal/JSON/Markdown CLI | `build_truth_table, export_report, main` |
| `tests/test_classifier.py` | Unit tests covering precedence, right-associative `->`, Unicode/keywords, invalid FBFs, and exports | `TestTruthTableClassifier` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Input["Propositional Formula"] --> Tok["tokenize()"]
    Tok --> AST["parse_formula() AST"]
    AST --> Table["build_truth_table() 2^n Rows"]
    Table --> Out["Terminal / JSON / UTF-8 Markdown"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Start["Parse Formula (FBF)"] --> Valid{"Valid syntax & vars <= 10?"}
    Valid -- No --> Err["Exit 1 (ValueError)"]
    Valid -- Yes --> Eval["Evaluate 2^n Valuations"]
    Eval --> AllT{"All rows True?"}
    AllT -- Yes --> Taut["TAUTOLOGY"]
    AllT -- No --> AllF{"All rows False?"}
    AllF -- Yes --> Cont["CONTRADICTION"]
    AllF -- No --> Conting["CONTINGENCY"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `parse_formula(formula)` | Well-formed formula (ASCII, Unicode, or keywords) | Builds AST respecting `NOT > AND > OR > IMPLIES > IFF` | Rejects empty strings, unbalanced parentheses, and unknown tokens |
| `build_truth_table(formula, max_vars=10)` | Valid AST with n ≤ 10 variables | Evaluates 2<sup>n</sup> rows (`True` first) and classifies | Guards against combinatorial explosion (`max_vars`) |
| `export_report(reports, path, fmt)` | `.md` or `.json` destination | Writes report via `with open(..., encoding="utf-8", newline="\n")` | Guarantees UTF-8 encoding and LF endings |

## How to Run (Local Deploy)

```powershell
python -m unittest discover -s tests -v
python classifier.py
python classifier.py --formula "(P -> Q) <-> (!Q -> !P)" --json
python classifier.py --export-downloads
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
=== Truth Table Classifier (COM150 Propositional Audit) ===
Formulas evaluated: 5

[TAUTOLOGY] P | !P
  vars=P | rows=2^1=2 | V=2 | F=0
[CONTRADICTION] P & !P
  vars=P | rows=2^1=2 | V=0 | F=2
[TAUTOLOGY] (P -> Q) <-> (!P | Q)
  vars=P,Q | rows=2^2=4 | V=4 | F=0
[TAUTOLOGY] !(P | Q) <-> (!P & !Q)
  vars=P,Q | rows=2^2=4 | V=4 | F=0
[CONTINGENCY] (P & Q) -> R
  vars=P,Q,R | rows=2^3=8 | V=7 | F=1
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Pure Python `stdlib` (`7/7` `unittest` passing). Natural next step is adding equivalence comparison and formal inference-rule verification on top of this AST engine.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Eliminar erros manuais em tabelas-verdade e validar se expressões booleanas são sempre verdadeiras, sempre falsas ou contingentes. | Aplicar fórmulas bem-formadas (FBF), precedência (`NOT > AND > OR > IMPLIES > IFF`) e tabelas 2<sup>n</sup> (**UNIVESP · COM150**). | Parser descendente recursivo e CLI em Python puro (`stdlib`) com `unittest` (7/7 passando) e exportação `--json` / Markdown. |

## Problema Real e Base Teórica

> Traduzindo **UNIVESP · COM150** (Fundamentos Matemáticos para Computação) para engenharia de software determinística, o Truth Table Classifier converte fórmulas proposicionais em AST, avalia todas as 2<sup>n</sup> combinações booleanas e classifica cada expressão em `TAUTOLOGY`, `CONTRADICTION` ou `CONTINGENCY`.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `logic_parser.py` | Tokenizador, parser descendente recursivo de FBF, nós AST e avaliador booleano | `tokenize, parse_formula, extract_variables, evaluate` |
| `classifier.py` | Gerador de valorações 2<sup>n</sup>, classificador semântico e CLI Terminal/JSON/Markdown | `build_truth_table, export_report, main` |
| `tests/test_classifier.py` | Testes unitários cobrindo precedência, `->` associativo à direita, Unicode/palavras-chave, FBFs inválidas e exportação | `TestTruthTableClassifier` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Input["Fórmula Proposicional"] --> Tok["tokenize()"]
    Tok --> AST["parse_formula() AST"]
    AST --> Table["build_truth_table() 2^n Linhas"]
    Table --> Out["Terminal / JSON / Markdown UTF-8"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Start["Analisar Fórmula (FBF)"] --> Valid{"Sintaxe válida e vars <= 10?"}
    Valid -- Não --> Err["Saída 1 (ValueError)"]
    Valid -- Sim --> Eval["Avaliar 2^n Valorações"]
    Eval --> AllT{"Todas V?"}
    AllT -- Sim --> Taut["TAUTOLOGY"]
    AllT -- Não --> AllF{"Todas F?"}
    AllF -- Sim --> Cont["CONTRADICTION"]
    AllF -- Não --> Conting["CONTINGENCY"]
```

## Contrato de Domínio e Guardrails

| Operação / Regra | Pré-condição | Efeito | Guardrail |
| :--- | :--- | :--- | :--- |
| `parse_formula(formula)` | Fórmula bem-formada (ASCII, Unicode ou palavras-chave) | Monta AST respeitando `NOT > AND > OR > IMPLIES > IFF` | Rejeita strings vazias, parênteses desbalanceados e tokens inválidos |
| `build_truth_table(formula, max_vars=10)` | AST válida com n ≤ 10 variáveis | Avalia 2<sup>n</sup> linhas (`V` primeiro) e classifica | Protege contra explosão combinatória (`max_vars`) |
| `export_report(reports, path, fmt)` | Destino `.md` ou `.json` | Grava relatório via `with open(..., encoding="utf-8", newline="\n")` | Garante codificação UTF-8 e quebras de linha LF |

## Como Executar (Deploy Local)

```powershell
python -m unittest discover -s tests -v
python classifier.py
python classifier.py --formula "(P -> Q) <-> (!Q -> !P)" --json
python classifier.py --export-downloads
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
=== Truth Table Classifier (COM150 Propositional Audit) ===
Formulas evaluated: 5

[TAUTOLOGY] P | !P
  vars=P | rows=2^1=2 | V=2 | F=0
[CONTRADICTION] P & !P
  vars=P | rows=2^1=2 | V=0 | F=2
[TAUTOLOGY] (P -> Q) <-> (!P | Q)
  vars=P,Q | rows=2^2=4 | V=4 | F=0
[TAUTOLOGY] !(P | Q) <-> (!P & !Q)
  vars=P,Q | rows=2^2=4 | V=4 | F=0
[CONTINGENCY] (P & Q) -> R
  vars=P,Q,R | rows=2^3=8 | V=7 | F=1
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Utilitário em Python puro (`stdlib`) com `7/7` testes `unittest` passando. A evolução natural é adicionar comparação de equivalências e validação de regras de inferência sobre esta mesma AST.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
