<div align="center">
  <h1>LexiCore Dictionary</h1>
  <p>
    <em>Asynchronous REST API Vocabulary &amp; Pronunciation Tool — Applied English &amp; Web Fetch (UNIVESP · LET100)</em><br>
    <em>Consulta Assíncrona de Vocabulário e Pronúncia via API REST — Inglês Técnico Aplicado (UNIVESP · LET100)</em>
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
| Eliminate context switching when looking up technical English definitions, phonetics, and audio. | Combine **UNIVESP · LET100** technical reading with asynchronous `fetch()` API integration. | Vanilla JS SPA handling loading states, 404 errors, and audio playback cleanly in browser. |

## Problem &amp; Applied Theory

> Built upon **UNIVESP · LET100** (Academic English), this tool turns vocabulary study into a practical front-end integration exercise: **querying a live Dictionary REST API asynchronously** with resilient error handling and Web Audio pronunciation.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `index.html` | Semantic search interface and phonetic/definition containers | `DOM structure` |
| `style.css` | Responsive dark-mode card layout and audio controls | `UI styling` |
| `app.js` | Async API fetch, keyboard Enter trigger, and audio playback | `handleEnter, renderData, playAudio` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    UI["index.html Input"] --> JS["app.js fetch()"]
    JS --> API["Dictionary REST API"]
    API --> Render["renderData() / playAudio()"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Input["Enter Word"] --> Empty{"Empty?"}
    Empty -- Yes --> Ignore["Guard empty query"]
    Empty -- No --> Fetch["GET /api/v2/entries/en/:word"]
    Fetch -- 200 OK --> Show["Render phonetics, meanings & audio"]
    Fetch -- 404 / Error --> Err["Show user-friendly error state"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `handleEnter(event)` | KeyPress == Enter | Triggers async lookup | Prevents blank requests |
| `renderData(payload)` | Valid JSON array from API | Renders meanings & examples | Graceful fallback when audio URL is missing |
| `playAudio(url)` | Non-empty audio URL | Plays native pronunciation | Handles missing audio tracks cleanly |

## How to Run (Local Deploy)

```powershell
start index.html
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Static HTML5/CSS3/Vanilla JS app — opens directly in browser with live REST API lookup.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Zero build tools required. Can be extended with `localStorage` search history and offline cache.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Evitar troca constante de abas ao consultar definições, fonética e áudio em inglês técnico. | Unir leitura técnica (**UNIVESP · LET100**) com consumo assíncrono de API REST via `fetch()`. | SPA em JavaScript puro tratando estados de carregamento, erro 404 e reprodução de áudio. |

## Problema Real e Base Teórica

> Apoiado em **UNIVESP · LET100** (Inglês Acadêmico), o projeto transforma o estudo de vocabulário em integração prática de front-end: **consumir uma API REST de dicionário de forma assíncrona**, tratando erros de rede e reprodução de áudio.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `index.html` | Interface semântica de busca e contêineres de resultado | `Estrutura DOM` |
| `style.css` | Layout responsivo em tema escuro e controles de áudio | `Estilização` |
| `app.js` | Requisição assíncrona, atalho Enter e player de áudio | `handleEnter, renderData, playAudio` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    UI["Input index.html"] --> JS["app.js fetch()"]
    JS --> API["API REST Dicionário"]
    API --> Render["renderData() / playAudio()"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Input["Digitar palavra"] --> Empty{"Vazio?"}
    Empty -- Sim --> Ignore["Ignorar busca vazia"]
    Empty -- Não --> Fetch["GET /api/v2/entries/en/:word"]
    Fetch -- 200 OK --> Show["Exibir fonética, significados e áudio"]
    Fetch -- 404 / Erro --> Err["Exibir mensagem de erro amigável"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `handleEnter(event)` | Tecla == Enter | Dispara consulta assíncrona | Bloqueia consultas vazias |
| `renderData(payload)` | JSON válido da API | Renderiza definições e exemplos | Fallback seguro se áudio estiver ausente |
| `playAudio(url)` | URL de áudio válida | Reproduz pronúncia nativa | Evita falha se faixa não existir |

## Como Executar (Deploy Local)

```powershell
start index.html
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Aplicação estática HTML5/CSS3/JS puro — abre direto no navegador com consulta real à API REST.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Zero ferramentas de build necessárias. Pode evoluir com histórico em `localStorage` e cache offline.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
