<div align="center">
  <h1>Text Democratizer NLP Readability Analyzer</h1>
  <p>
    <em>Portuguese Flesch Readability CLI Analyzer — Applied NLP &amp; Clarity Metrics (UNIVESP · LET110)</em><br>
    <em>Analisador CLI de Legibilidade Flesch em Português — NLP e Clareza Textual (UNIVESP · LET110)</em>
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
| Detect overly dense institutional or technical texts that hurt comprehension. | Apply **UNIVESP · LET110** textual clarity principles via Portuguese Flesch Readability formula. | Pure Python regex/syllable analyzer processing `amostra_academica.txt` deterministically. |

## Problem &amp; Applied Theory

> Grounded in **UNIVESP · LET110** (Reading and Text Production), this CLI measures whether documentation or public notices are accessible by computing **sentence length, syllable density, and the Portuguese Flesch Readability Index**.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `democratizer.py` | Syllable counter, Flesch index calculation, and score band classifier | `count_syllables, calculate_flesch_index, interpret_score, analyze_document` |
| `amostra_academica.txt` | Sample Portuguese text evaluated by the analyzer | `Text input` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Txt[("amostra_academica.txt")] --> Parse["analyze_document()"]
    Parse --> Syl["count_syllables()"]
    Syl --> Calc["calculate_flesch_index()"]
    Calc --> Band["interpret_score()"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Load["Load UTF-8 Text"] --> Split["Extract words & sentences"]
    Split --> Empty{"Words == 0?"}
    Empty -- Yes --> Stop["Guard zero-division"]
    Empty -- No --> Score["Compute Flesch PT & classify readability band"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `count_syllables(word)` | Alpha token | Counts Portuguese vowel groups | Minimum floor of 1 syllable |
| `calculate_flesch_index(...)` | Non-zero words & sentences | Returns Flesch PT score | Guards empty input cleanly |
| `interpret_score(score)` | Numeric Flesch index | Maps score to readability tier | Covers Very Easy to Very Hard |

## How to Run (Local Deploy)

```powershell
python democratizer.py
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Evaluates amostra_academica.txt and prints word count, sentence count, syllables/word, and Flesch PT tier.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Built with Python `re` and `pathlib` only. Can be extended with CLI file-path arguments and JSON report export.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Detectar textos técnicos ou institucionais densos que prejudicam a compreensão. | Aplicar princípios de clareza (**UNIVESP · LET110**) via índice Flesch adaptado ao português. | Analisador Python puro processando `amostra_academica.txt` de forma determinística. |

## Problema Real e Base Teórica

> Baseado em **UNIVESP · LET110** (Leitura e Produção de Textos), este CLI avalia se documentações e comunicados estão acessíveis calculando **tamanho médio de frase, sílabas por palavra e Índice de Legibilidade Flesch adaptado ao português**.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `democratizer.py` | Contador silábico, cálculo Flesch e classificação de clareza | `count_syllables, calculate_flesch_index, interpret_score, analyze_document` |
| `amostra_academica.txt` | Texto de amostra em português analisado pelo script | `Entrada de texto` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Txt[("amostra_academica.txt")] --> Parse["analyze_document()"]
    Parse --> Syl["count_syllables()"]
    Syl --> Calc["calculate_flesch_index()"]
    Calc --> Band["interpret_score()"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Load["Carregar texto UTF-8"] --> Split["Extrair palavras e frases"]
    Split --> Empty{"Palavras == 0?"}
    Empty -- Sim --> Stop["Evitar divisão por zero"]
    Empty -- Não --> Score["Calcular Flesch PT e classificar faixa"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `count_syllables(word)` | Token alfabético | Conta grupos vocálicos em PT | Piso mínimo de 1 sílaba |
| `calculate_flesch_index(...)` | Palavras e frases > 0 | Retorna índice Flesch PT | Protege contra entrada vazia |
| `interpret_score(score)` | Índice numérico | Classifica nível de leitura | Cobre de Muito Fácil a Muito Difícil |

## Como Executar (Deploy Local)

```powershell
python democratizer.py
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Analisa amostra_academica.txt e exibe contagem de palavras, frases, sílabas/palavra e faixa Flesch PT.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Construído apenas com `re` e `pathlib` nativos. Pode evoluir com argumento de arquivo via CLI e exportação JSON.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
