<div align="center">
  <h1>Set Analyzer Pro</h1>
  <p>
    <em>Interactive Set Theory &amp; Data Reconciliation Tool — Applied Discrete Math (UNIVESP · MMB002)</em><br>
    <em>Ferramenta Interativa de Teoria dos Conjuntos e Conciliação de Dados (UNIVESP · MMB002)</em>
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
| Reconcile two lists quickly (find overlaps, missing items, or unique records without Excel formulas). | Apply **UNIVESP · MMB002** set operations (`A ∩ B`, `A - B`, `B - A`, `A ∪ B`) using ES6 `Set`. | Instant browser computation with one-click clipboard export (`copyResult`). |

## Problem &amp; Applied Theory

> Using **UNIVESP · MMB002** (Basic Mathematics) as its theoretical base, Set Analyzer Pro solves a common operations and data-qa task: **comparing two raw lists (emails, SKUs, IDs)** to isolate intersections, differences, and deduplicated unions.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `index.html` | Dual list inputs and operation buttons | `UI layout` |
| `style.css` | Clean responsive dashboard styling | `Visual tokens` |
| `app.js` | Set parsing, algebraic operations, rendering, and clipboard copy | `getSets, calculateIntersection, calculateDifferenceA, calculateUnion, copyResult` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Inputs["List A & List B"] --> Parse["getSets() -> ES6 Set"]
    Parse --> Ops["Intersection / Diff A / Diff B / Union"]
    Ops --> Out["renderResult() & copyResult()"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Raw["Raw comma/newline items"] --> Norm["Trim & deduplicate via Set"]
    Norm --> Op{"Selected Operation"}
    Op --> Res["Display count + formatted items"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `getSets()` | Raw text inputs A and B | Normalizes into deduplicated `Set` objects | Ignores blank tokens |
| `calculateIntersection()` | Two `Set` instances | Returns elements present in both A and B | O(n) membership via `Set.has` |
| `copyResult()` | Non-empty result output | Copies clean list to clipboard | Prevents manual selection errors |

## How to Run (Local Deploy)

```powershell
start index.html
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Runs offline in any modern browser; supports instant switching across Intersection, A-B, B-A, and Union.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Zero external dependencies. Natural evolution includes CSV file drag-and-drop import.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Conciliar duas listas rapidamente (interseções, ausências e união sem fórmulas complexas). | Aplicar teoria dos conjuntos (**UNIVESP · MMB002**: `A ∩ B`, `A - B`, `B - A`, `A ∪ B`) via `Set` ES6. | Cálculo instantâneo no navegador com cópia direta para área de transferência (`copyResult`). |

## Problema Real e Base Teórica

> Usando **UNIVESP · MMB002** (Matemática Básica) como base teórica, o Set Analyzer Pro resolve uma dor comum de operação e dados: **comparar duas listas brutas (e-mails, SKUs, IDs)** para extrair interseções, diferenças e união sem duplicidades.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `index.html` | Entradas duplas de listas e botões de operação | `Layout UI` |
| `style.css` | Estilização responsiva limpa | `Tokens visuais` |
| `app.js` | Parsing de conjuntos, operações algébricas e cópia | `getSets, calculateIntersection, calculateDifferenceA, calculateUnion, copyResult` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Inputs["Listas A e B"] --> Parse["getSets() -> Set ES6"]
    Parse --> Ops["Interseção / Dif A / Dif B / União"]
    Ops --> Out["renderResult() e copyResult()"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Raw["Itens separados por vírgula/linha"] --> Norm["Normalizar e deduplicar via Set"]
    Norm --> Op{"Operação escolhida"}
    Op --> Res["Exibir contagem e itens formatados"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `getSets()` | Textos brutos A e B | Normaliza em objetos `Set` sem duplicatas | Ignora tokens vazios |
| `calculateIntersection()` | Duas instâncias `Set` | Retorna elementos presentes em A e B | Busca O(n) via `Set.has` |
| `copyResult()` | Resultado não vazio | Copia lista limpa para o clipboard | Evita erro de seleção manual |

## Como Executar (Deploy Local)

```powershell
start index.html
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Roda offline em qualquer navegador moderno; alterna instantaneamente entre Interseção, A-B, B-A e União.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Sem dependências externas. Pode evoluir com importação drag-and-drop de arquivos CSV.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
