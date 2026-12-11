<div align="center">
  <h1>LGPD Data Anonymizer</h1>
  <p>
    <em>Deterministic PII Masking Pipeline for CSV Exports — Applied Ethics &amp; Privacy (UNIVESP · SOC100)</em><br>
    <em>Pipeline Determinístico de Mascaramento de PII em CSV — Ética e Privacidade Aplicadas (UNIVESP · SOC100)</em>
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
| Prevent raw CPF, email, and salary leaks when sharing CSV datasets for testing or analytics. | Translate **UNIVESP · SOC100** data ethics &amp; LGPD principles into deterministic masking rules. | Pure Python `csv` streaming script producing `clientes_anonimizados.csv` without altering source data. |

## Problem &amp; Applied Theory

> Rather than treating **UNIVESP · SOC100** as abstract legislation, this tool solves a practical data-handling risk: **sanitizing sensitive PII columns in CSV exports before sharing**. It reads `clientes_base.csv` in streaming mode and writes masked records to a separate file.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `anonymizer.py` | CSV reader/writer and deterministic PII masking functions | `mask_cpf, mask_email, mask_salary, process_database` |
| `clientes_base.csv` | Sample raw dataset with synthetic CPF, email, and salary columns | `CSV input` |
| `clientes_anonimizados.csv` | Generated sanitized output safe for downstream use | `CSV output` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    In[("clientes_base.csv")] --> Proc["process_database()"]
    Proc --> CPF["mask_cpf()"]
    Proc --> Mail["mask_email()"]
    Proc --> Sal["mask_salary()"]
    CPF & Mail & Sal --> Out[("clientes_anonimizados.csv")]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Start["Read CSV Row"] --> Check{"Valid CPF / Email?"}
    Check -- Yes --> Mask["Mask middle digits & local-part; bracket salary"]
    Check -- No --> Safe["Fallback safe placeholder"]
    Mask & Safe --> Write["Write row to clientes_anonimizados.csv"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `mask_cpf(cpf)` | String containing digits | Keeps edge digits, masks middle | Non-destructive fallback on malformed CPF |
| `mask_email(email)` | Contains `@` separator | Masks local-part preserving domain | Returns masked placeholder if invalid |
| `mask_salary(val)` | Numeric salary string | Buckets into privacy salary band | Prevents exact compensation inference |
| `process_database()` | Readable input CSV | Writes new sanitized CSV file | Never overwrites `clientes_base.csv` |

## How to Run (Local Deploy)

```powershell
python anonymizer.py
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Input: clientes_base.csv -> Output: clientes_anonimizados.csv
CPF, email, and salary columns masked without altering raw file.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Uses Python's built-in `csv` module with zero external dependencies. Natural evolution includes CLI flags (`argparse`) for custom input/output paths and `unittest` coverage.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Evitar vazamento de CPF, e-mail e salário ao compartilhar planilhas CSV para testes ou análise. | Converter princípios de ética e LGPD (**UNIVESP · SOC100**) em regras determinísticas de anonimização. | Script Python usando apenas `csv` padrão gerando `clientes_anonimizados.csv` sem alterar a base original. |

## Problema Real e Base Teórica

> Em vez de tratar **UNIVESP · SOC100** como legislação abstrata, esta ferramenta resolve um risco prático de engenharia: **sanitizar colunas sensíveis (PII) em CSVs antes de compartilhamento**. O script lê `clientes_base.csv` e grava uma cópia mascarada sem tocar no arquivo original.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `anonymizer.py` | Leitura/escrita CSV e funções determinísticas de mascaramento | `mask_cpf, mask_email, mask_salary, process_database` |
| `clientes_base.csv` | Base de entrada sintética com CPF, e-mail e salário | `Entrada CSV` |
| `clientes_anonimizados.csv` | Arquivo sanitizado gerado para compartilhamento seguro | `Saída CSV` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    In[("clientes_base.csv")] --> Proc["process_database()"]
    Proc --> CPF["mask_cpf()"]
    Proc --> Mail["mask_email()"]
    Proc --> Sal["mask_salary()"]
    CPF & Mail & Sal --> Out[("clientes_anonimizados.csv")]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Start["Ler linha CSV"] --> Check{"CPF / E-mail válidos?"}
    Check -- Sim --> Mask["Mascarar dígitos centrais, usuário e faixa salarial"]
    Check -- Não --> Safe["Aplicar fallback seguro"]
    Mask & Safe --> Write["Gravar em clientes_anonimizados.csv"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `mask_cpf(cpf)` | String com dígitos | Preserva pontas e mascara miolo | Fallback seguro em CPF malformado |
| `mask_email(email)` | Contém separador `@` | Mascara usuário mantendo domínio | Retorna marcador seguro se inválido |
| `mask_salary(val)` | Valor numérico | Agrupa em faixa salarial | Impede inferência exata de renda |
| `process_database()` | CSV de entrada legível | Gera novo CSV anonimizado | Nunca sobrescreve `clientes_base.csv` |

## Como Executar (Deploy Local)

```powershell
python anonymizer.py
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Entrada: clientes_base.csv -> Saída: clientes_anonimizados.csv
Colunas de CPF, e-mail e salário mascaradas sem alterar a base original.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Usa apenas o módulo nativo `csv` do Python. Evoluções naturais incluem flags CLI (`argparse`) para caminhos dinâmicos e suíte `unittest`.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
