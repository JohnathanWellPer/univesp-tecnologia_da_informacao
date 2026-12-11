<div align="center">
  <h1>MindFlow Problem Solver</h1>
  <p>
    <em>4-Pillar Computational Thinking Scoping Wizard — Applied Problem Decomposition (UNIVESP · COM100)</em><br>
    <em>Assistente de Estruturação de Problemas em 4 Pilares — Decomposição Aplicada (UNIVESP · COM100)</em>
  </p>
  <p>
    <a href="https://developer.mozilla.org/docs/Web/HTML"><img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5" /></a>
    <a href="https://developer.mozilla.org/docs/Web/CSS"><img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3" /></a>
    <a href="https://developer.mozilla.org/docs/Web/JavaScript"><img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" /></a>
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
| Turn vague operational problems into structured, actionable specs before writing code. | Apply **UNIVESP · COM100** 4 pillars (Decomposition, Pattern Recognition, Abstraction, Algorithm). | Interactive multi-step JavaScript state machine guiding scoping from problem to action plan. |

## Problem &amp; Applied Theory

> Inspired by **UNIVESP · COM100** (Computational Thinking), MindFlow translates problem-solving theory into a **structured 4-stage scoping workflow** for breaking down messy tasks, categorizing patterns, filtering noise, and exporting a clear execution checklist.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `index.html` | 4-step wizard UI and final blueprint output | `Step containers` |
| `style.css` | Step indicator and card layout styling | `UI styles` |
| `app.js` | Wizard navigation, task decomposition, pattern tagging, and abstraction filter | `showStep, startDecomposition, addTask, goToPatterns, goToAbstraction` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    S1["1. Decomposition"] --> S2["2. Patterns"]
    S2 --> S3["3. Abstraction"]
    S3 --> S4["4. Algorithm Blueprint"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Start["Define Problem"] --> Tasks["Add Sub-tasks"]
    Tasks --> Cat["Tag Patterns"]
    Cat --> Filter["Toggle Essential vs Noise"]
    Filter --> Out["Generate Actionable Algorithm"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `startDecomposition()` | Non-empty problem title | Advances to task breakdown | Blocks empty problem statements |
| `updateCategory(idx, val)` | Valid task index | Assigns pattern category | Maintains structured array state |
| `updateEssential(idx, bool)` | Valid task index | Filters essential vs non-essential steps | Drives final algorithm summary |

## How to Run (Local Deploy)

```powershell
start index.html
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Interactive 4-step browser wizard running offline with pure HTML5/CSS3/JS.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Zero external dependencies. Can be extended with Markdown export for project READMEs or issue trackers.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Transformar problemas operacionais vagos em escopos claros antes de escrever código. | Aplicar os 4 pilares de **UNIVESP · COM100** (Decomposição, Padrões, Abstração, Algoritmo). | Máquina de estados em JavaScript guiando a estruturação até o plano executável. |

## Problema Real e Base Teórica

> Inspirado em **UNIVESP · COM100** (Pensamento Computacional), o MindFlow traduz a teoria em um **fluxo guiado de 4 etapas** para quebrar demandas complexas, classificar padrões, filtrar ruído e gerar um roteiro objetivo de execução.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `index.html` | Assistente em 4 passos e saída do plano final | `Contêineres de etapa` |
| `style.css` | Indicador de progresso e layout de cards | `Estilos UI` |
| `app.js` | Navegação de etapas, decomposição, padrões e abstração | `showStep, startDecomposition, addTask, goToPatterns, goToAbstraction` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    S1["1. Decomposição"] --> S2["2. Padrões"]
    S2 --> S3["3. Abstração"]
    S3 --> S4["4. Algoritmo / Plano"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Start["Definir Problema"] --> Tasks["Adicionar Subtarefas"]
    Tasks --> Cat["Classificar Padrões"]
    Cat --> Filter["Marcar Essencial vs Ruído"]
    Filter --> Out["Gerar Roteiro Executável"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `startDecomposition()` | Título do problema não vazio | Avança para quebra de tarefas | Bloqueia problema em branco |
| `updateCategory(idx, val)` | Índice de tarefa válido | Atribui categoria de padrão | Mantém estado consistente |
| `updateEssential(idx, bool)` | Índice de tarefa válido | Filtra etapas essenciais vs ruído | Alimenta o algoritmo final |

## Como Executar (Deploy Local)

```powershell
start index.html
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Assistente interativo em 4 etapas rodando offline com HTML5/CSS3/JS puros.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Zero dependências externas. Pode evoluir com exportação direta em Markdown para issues ou documentação.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
