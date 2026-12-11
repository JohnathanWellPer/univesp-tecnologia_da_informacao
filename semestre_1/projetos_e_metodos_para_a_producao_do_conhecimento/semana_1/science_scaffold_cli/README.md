<div align="center">
  <h1>Science Scaffold CLI</h1>
  <p>
    <em>Automated Technical &amp; Academic Proposal Generator — Applied Methodology (UNIVESP · INT100)</em><br>
    <em>Gerador CLI de Escopo e Projetos Técnicos/Acadêmicos — Metodologia Aplicada (UNIVESP · INT100)</em>
  </p>
  <p>
    <a href="https://docs.python.org/3/"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
    <a href="https://www.markdownguide.org/"><img src="https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white" alt="Markdown" /></a>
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
| Eliminate blank-page friction and formatting errors when structuring technical/research proposals. | Turn **UNIVESP · INT100** scientific methodology into an interactive CLI with infinitive-verb validation. | Generates clean structured Markdown (`projeto_esboco.md`) ready for documentation workflows. |

## Problem &amp; Applied Theory

> Grounded in **UNIVESP · INT100** (Projects and Methods), Science Scaffold CLI automates structured project scoping via an interactive interview that enforces **actionable infinitive-verb objectives** and outputs clean Markdown.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `scaffold.py` | Interactive interview, verb validator, and Markdown generator | `validate_verb, run_interview, generate_markdown` |
| `projeto_esboco.md` | Generated structured proposal artifact | `Markdown output` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    CLI["run_interview()"] --> Val["validate_verb()"]
    Val --> Gen["generate_markdown()"]
    Gen --> Out[("projeto_esboco.md")]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Ask["Prompt Title, Problem, Objective"] --> Verb{"Ends with ar/er/ir?"}
    Verb -- No --> Warn["Re-prompt infinitive verb"]
    Verb -- Yes --> Write["Write projeto_esboco.md"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `validate_verb(text)` | Objective string | Checks Portuguese infinitive ending (`ar/er/ir`) | Re-prompts until valid |
| `run_interview()` | Interactive stdin | Collects title, theme, problem, justification, objectives | Prevents incomplete sections |
| `generate_markdown(data)` | Validated dictionary | Exports structured `.md` file | UTF-8 safe output |

## How to Run (Local Deploy)

```powershell
python scaffold.py
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Interactive CLI writes projeto_esboco.md with validated objective verbs and structured sections.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Pure Python `stdlib`. Natural evolution includes `--non-interactive` JSON input and BibTeX citation formatting.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Eliminar bloqueio de página em branco e falhas estruturais ao redigir anteprojetos técnicos. | Transformar metodologia (**UNIVESP · INT100**) em CLI interativa com validação de verbos no infinitivo. | Gera documento Markdown estruturado (`projeto_esboco.md`) pronto para versionamento. |

## Problema Real e Base Teórica

> Apoiado em **UNIVESP · INT100** (Projetos e Métodos), o Science Scaffold CLI automatiza a estruturação de propostas via entrevista interativa que valida **objetivos com verbos no infinitivo** e exporta Markdown padronizado.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `scaffold.py` | Entrevista interativa, validador de verbos e gerador Markdown | `validate_verb, run_interview, generate_markdown` |
| `projeto_esboco.md` | Documento de proposta gerado pela CLI | `Saída Markdown` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    CLI["run_interview()"] --> Val["validate_verb()"]
    Val --> Gen["generate_markdown()"]
    Gen --> Out[("projeto_esboco.md")]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Ask["Solicitar Título, Problema, Objetivo"] --> Verb{"Termina em ar/er/ir?"}
    Verb -- Não --> Warn["Solicitar verbo no infinitivo"]
    Verb -- Sim --> Write["Gravar projeto_esboco.md"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `validate_verb(text)` | Texto do objetivo | Valida terminação no infinitivo (`ar/er/ir`) | Solicita correção até validar |
| `run_interview()` | Entrada interativa | Coleta título, tema, problema, justificativa e objetivos | Evita seções incompletas |
| `generate_markdown(data)` | Dicionário validado | Exporta arquivo `.md` estruturado | Saída segura em UTF-8 |

## Como Executar (Deploy Local)

```powershell
python scaffold.py
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
CLI interativa gera projeto_esboco.md com objetivos validados no infinitivo e seções estruturadas.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Python puro (`stdlib`). Evoluções naturais incluem modo `--non-interactive` via JSON e formatação de referências.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
