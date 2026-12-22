<div align="center">
  <h1>Abstraction Layer Auditor</h1>
  <p>
    <em>Six-Layer Computing Incident Triage &amp; Workload Paradigm Auditor — Foundations of Computing (UNIVESP · COM140)</em><br>
    <em>Auditor de Triagem de Incidentes nas 6 Camadas da Computação e Paradigmas de Carga — Conceitos de Computação (UNIVESP · COM140)</em>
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
| Prevent misrouted incident debugging (e.g., blaming application code for an OS file lock or network latency). | Apply **UNIVESP · COM140** 6 abstraction layers (Dale &amp; Lewis Ch. 1), 3 pillars (Data/Hardware/Software), and classical vs. quantum scope. | Pure Python `stdlib` CLI with `unittest` suite (4/4 passing, incl. Markdown/HTML hygiene) and `--json` / Markdown export. |

## Problem &amp; Applied Theory

> Translating **UNIVESP · COM140** (Introduction to Computing Concepts) into practical operations triage, Abstraction Layer Auditor maps concrete fault signals to the right abstraction layer (`L1 Information` through `L6 Communication`) and flags quantum-candidate workloads with a grounded classical-vs-quantum advisory.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `layer_model.py` | 6-layer catalog, 3-pillar mapping, signal normalizer, and deterministic classifier | `LAYERS, IncidentCase, AuditFinding, classify_incident` |
| `auditor.py` | Built-in 7-case suite, ad-hoc `--signal` triage, and Terminal/JSON/Markdown CLI | `DEFAULT_INCIDENTS, run_audit, export_report, main` |
| `tests/test_auditor.py` | Unit tests covering all 6 layers, quantum note, unknown fallback, and README/Markdown hygiene | `TestAbstractionLayerAuditor` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Case["IncidentCase / --signal"] --> Norm["Signal Normalization"]
    Norm --> Match["classify_incident() vs. L1-L6"]
    Match --> Out["Terminal / JSON / UTF-8 Markdown"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Start["Receive Incident Signals"] --> Empty{"Non-empty signals?"}
    Empty -- No --> Err["Exit 1 (ValueError)"]
    Empty -- Yes --> Match{"Match in L1..L6 catalog?"}
    Match -- No --> Low["LOW Confidence (Unclassified)"]
    Match -- Yes --> Hit["HIGH (>=2) or MEDIUM (1) + First Check"]
    Hit --> Q{"quantum_candidate?"}
    Q -- Yes --> Adv["Attach Classical vs. Quantum Advisory"]
    Q -- No --> Done["Emit Report"]
    Adv --> Done
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `classify_incident(case)` | At least 1 non-empty signal | Returns best-matching layer (`L1–L6`), pillar, confidence, and first check | Graceful `unclassified` (`LOW`) fallback for unknown signals |
| `run_audit(cases=None)` | Built-in 7 cases or ad-hoc `--signal` | Aggregates layer findings and quantum advisories | Exits with code `1` on blank `--signal` input |
| `export_report(report, path, fmt)` | `.md` or `.json` target path | Writes UTF-8 output with LF endings | Zero raw LaTeX and escaped `\|` in table cells |

## How to Run (Local Deploy)

```powershell
python -m unittest discover -s tests -v
python auditor.py
python auditor.py --signal file_lock_contention --title "Worker lock"
python auditor.py --export-downloads
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
=== Abstraction Layer Auditor (COM140 6-Layer Triage) ===
Cases: 7 | Layers cataloged: 6 | Quantum advisories: 1

  inc_01_utf8_csv            | L1 Information       | Data              | HIGH   | Corrupted accented characters in imported CSV
  inc_02_ssd_degradation     | L2 Hardware          | Hardware          | HIGH   | Host storage read errors under load
  inc_03_shared_state_bug    | L3 Programming       | Software          | MEDIUM | User permissions mutated by shallow copy
  inc_04_worker_deadlock     | L4 Operating System  | Software          | HIGH   | Background worker stuck on locked log file
  inc_05_pricing_guard       | L5 Application       | Software          | HIGH   | Checkout accepted negative-margin discount
  inc_06_api_gateway_timeout | L6 Communication     | Hardware/Software | HIGH   | Intermittent external API gateway failures
  inc_07_quantum_niche_check | L5 Application       | Software          | MEDIUM | Large combinatorial route scheduling evaluation
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Pure Python `stdlib` (`4/4` `unittest` passing). Can be extended with custom JSON incident catalogs for team runbooks.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Evitar triagem errada de incidentes (ex.: culpar código de negócio por lock de SO ou latência de rede). | Aplicar as 6 camadas de abstração (**UNIVESP · COM140**, Dale &amp; Lewis Cap. 1), os 3 pilares e escopo clássico vs. quântico. | CLI em Python puro (`stdlib`) com `unittest` (4/4 passando, incl. higiene Markdown/HTML) e exportação `--json` / Markdown. |

## Problema Real e Base Teórica

> Traduzindo **UNIVESP · COM140** (Introdução a Conceitos de Computação) para triagem prática de operações, o Abstraction Layer Auditor mapeia sinais de falha para a camada correta (`L1 Informação` até `L6 Comunicação`) e sinaliza cargas candidatas a computação quântica com recomendação realista.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `layer_model.py` | Catálogo das 6 camadas, mapeamento dos 3 pilares, normalizador de sinais e classificador determinístico | `LAYERS, IncidentCase, AuditFinding, classify_incident` |
| `auditor.py` | Suíte padrão com 7 casos, triagem avulsa `--signal` e CLI Terminal/JSON/Markdown | `DEFAULT_INCIDENTS, run_audit, export_report, main` |
| `tests/test_auditor.py` | Testes unitários cobrindo as 6 camadas, aviso quântico, fallback desconhecido e higiene README/Markdown | `TestAbstractionLayerAuditor` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Case["IncidentCase / --signal"] --> Norm["Normalização de Sinais"]
    Norm --> Match["classify_incident() vs. L1-L6"]
    Match --> Out["Terminal / JSON / Markdown UTF-8"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Start["Receber Sinais"] --> Empty{"Sinais válidos?"}
    Empty -- Não --> Err["Saída 1 (ValueError)"]
    Empty -- Sim --> Match{"Correspondência em L1..L6?"}
    Match -- Não --> Low["Confiança LOW (Não Classificado)"]
    Match -- Sim --> Hit["HIGH (>=2) ou MEDIUM (1) + Checagem Inicial"]
    Hit --> Q{"quantum_candidate?"}
    Q -- Sim --> Adv["Anexar Aviso Clássico vs. Quântico"]
    Q -- Não --> Done["Emitir Relatório"]
    Adv --> Done
```

## Contrato de Domínio e Guardrails

| Operação / Regra | Pré-condição | Efeito | Guardrail |
| :--- | :--- | :--- | :--- |
| `classify_incident(case)` | Pelo menos 1 sinal não vazio | Retorna camada (`L1–L6`), pilar, confiança e checagem inicial | Fallback `unclassified` (`LOW`) para sinais desconhecidos |
| `run_audit(cases=None)` | 7 casos padrão ou `--signal` avulso | Consolida achados por camada e avisos quânticos | Encerra com código `1` se `--signal` estiver vazio |
| `export_report(report, path, fmt)` | Destino `.md` ou `.json` | Grava em UTF-8 com quebra LF | Zero LaTeX cru e `\|` escapado em tabelas |

## Como Executar (Deploy Local)

```powershell
python -m unittest discover -s tests -v
python auditor.py
python auditor.py --signal file_lock_contention --title "Worker lock"
python auditor.py --export-downloads
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
=== Abstraction Layer Auditor (COM140 6-Layer Triage) ===
Cases: 7 | Layers cataloged: 6 | Quantum advisories: 1

  inc_01_utf8_csv            | L1 Information       | Data              | HIGH   | Corrupted accented characters in imported CSV
  inc_02_ssd_degradation     | L2 Hardware          | Hardware          | HIGH   | Host storage read errors under load
  inc_03_shared_state_bug    | L3 Programming       | Software          | MEDIUM | User permissions mutated by shallow copy
  inc_04_worker_deadlock     | L4 Operating System  | Software          | HIGH   | Background worker stuck on locked log file
  inc_05_pricing_guard       | L5 Application       | Software          | HIGH   | Checkout accepted negative-margin discount
  inc_06_api_gateway_timeout | L6 Communication     | Hardware/Software | HIGH   | Intermittent external API gateway failures
  inc_07_quantum_niche_check | L5 Application       | Software          | MEDIUM | Large combinatorial route scheduling evaluation
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Utilitário em Python puro (`stdlib`) com `4/4` testes `unittest` passando. Pode evoluir para ler catálogos de incidentes customizados em JSON.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
