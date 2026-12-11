<div align="center">
  <h1>Diagnostic CLI</h1>
  <p>
    <em>Deterministic L1 IT Support Triage Tree — Applied Algorithms (UNIVESP · COM110)</em><br>
    <em>Árvore Determinística de Triagem de Suporte N1 — Algoritmos Aplicados (UNIVESP · COM110)</em>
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
| Standardize L1 hardware, network, and OS fault triage so basic checks are never skipped. | Apply **UNIVESP · COM110** conditional branching and input normalization in Python. | Zero-dependency CLI tested interactively on Windows Terminal / PowerShell. |

## Problem &amp; Applied Theory

> Translating **UNIVESP · COM110** (Algorithms & Programming I) into real support operations, Diagnostic CLI implements a **deterministic L1 troubleshooting decision tree** that isolates power, network, and OS symptoms step by step.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `diagnostic.py` | Step formatter, input normalization, and conditional fault-triage flow | `print_step, main` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Op["Operator Input"] --> Norm["Lower/Strip Normalization"]
    Norm --> Tree["main() Decision Tree"]
    Tree --> Out["print_step() Actionable Check"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Start["Start Triage"] --> Power{"Powers on?"}
    Power -- No --> PwrFix["Check PSU, cable & outlet"]
    Power -- Yes --> Net{"Network up?"}
    Net -- No --> NetFix["Check adapter, IP & DNS"]
    Net -- Yes --> OSFix["Inspect OS & service logs"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `print_step(msg)` | Diagnostic step string | Formats structured triage output | Consistent operator readability |
| `main()` | Normalized `y`/`n` input | Walks hardware -> network -> OS branches | Safely handles unexpected responses |

## How to Run (Local Deploy)

```powershell
python diagnostic.py
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Interactive L1 triage tree guiding operator through power, network, and OS checks.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Pure Python `stdlib` script. Natural evolution includes `--json` diagnostic export and `unittest` cases with mocked `stdin`.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Padronizar triagem N1 de hardware, rede e SO sem pular checagens básicas. | Aplicar ramificação condicional e normalização de entrada (**UNIVESP · COM110**) em Python. | CLI sem dependências externas validada no Windows Terminal / PowerShell. |

## Problema Real e Base Teórica

> Traduzindo **UNIVESP · COM110** (Algoritmos e Programação I) para a rotina real de suporte, o Diagnostic CLI implementa uma **árvore de decisão determinística para triagem N1**, isolando falhas de energia, rede e sistema operacional passo a passo.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `diagnostic.py` | Formatador de etapas, normalização de entrada e fluxo condicional de triagem | `print_step, main` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Op["Entrada do Operador"] --> Norm["Normalização strip/lower"]
    Norm --> Tree["Árvore main()"]
    Tree --> Out["print_step() Ação Recomendada"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Start["Iniciar Triagem"] --> Power{"Liga?"}
    Power -- Não --> PwrFix["Checar fonte, cabo e tomada"]
    Power -- Sim --> Net{"Rede ativa?"}
    Net -- Não --> NetFix["Checar adaptador, IP e DNS"]
    Net -- Sim --> OSFix["Inspecionar SO e logs de serviço"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `print_step(msg)` | Texto da etapa | Formata saída estruturada de triagem | Leitura clara para o operador |
| `main()` | Entrada normalizada `s`/`n` | Percorre ramos hardware -> rede -> SO | Trata entradas inesperadas com segurança |

## Como Executar (Deploy Local)

```powershell
python diagnostic.py
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Árvore interativa de triagem N1 guiando o operador em checagens de energia, rede e SO.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Script em Python puro (`stdlib`). Pode evoluir com exportação `--json` de laudo e testes `unittest` com `stdin` simulado.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
