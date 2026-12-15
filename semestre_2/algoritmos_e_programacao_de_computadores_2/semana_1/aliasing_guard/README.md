<div align="center">
  <h1>Aliasing Guard</h1>
  <p>
    <em>Automated Python Reference Aliasing &amp; Accidental Mutation Detector — Applied Algorithms (UNIVESP · COM120)</em><br>
    <em>Detector Automatizado de Aliasing de Referências e Mutação Acidental em Python — Algoritmos Aplicados (UNIVESP · COM120)</em>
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
| Prevent silent side effects when mutable Python lists or nested dictionaries are passed by reference or shallow-copied. | Apply **UNIVESP · COM120** memory references (`id()`), mutables vs. immutables, defensive copy, and UTF-8 file I/O. | Pure Python `stdlib` CLI with `unittest` suite (4/4 passing) and `--json` / Markdown report export. |

## Problem &amp; Applied Theory

> Translating **UNIVESP · COM120** (Algorithms &amp; Programming II) into practical software quality, Aliasing Guard audits **whether an operation leaks mutations back to the original object via shared memory references or stays safely isolated**.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `detector.py` | Reference/aliasing audit suite, nested `id()` path scanner, and CLI report exporter | `find_shared_mutable_paths, run_default_suite, export_report, main` |
| `tests/test_detector.py` | Automated unit tests covering leak detection, isolation, UTF-8/LF export, and JSON output | `TestAliasingGuard` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Suite["run_default_suite()"] --> Scan["id() &amp; find_shared_mutable_paths()"]
    Scan --> Eval["Mutate Candidate &amp; Compare State"]
    Eval --> Out["Terminal / JSON / UTF-8 Markdown Report"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Start["Run Scenario"] --> TopID{"Top-level id() shared?"}
    TopID -- Yes --> Leak["LEAKED (Direct Aliasing)"]
    TopID -- No --> Nested{"Nested mutable id() shared?"}
    Nested -- Yes --> Trap["LEAKED (Shallow Copy Trap)"]
    Nested -- No --> Mutated{"Original mutated?"}
    Mutated -- Yes --> Leak
    Mutated -- No --> Safe["ISOLATED"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `find_shared_mutable_paths(orig, cand)` | Nested `dict`/`list`/`set` structures | Returns exact paths sharing memory `id()` | Catches shallow copy leaks on inner containers |
| `run_default_suite()` | Zero external dependencies | Runs 5 memory/aliasing scenarios | Separates immutable rebind, flat copy, and `deepcopy` |
| `export_report(results, path, fmt)` | Target `.md` or `.json` path | Writes report via `with open(..., encoding="utf-8", newline="\n")` | Prevents `\r\n` drift across Windows/Unix |

## How to Run (Local Deploy)

```powershell
python -m unittest discover -s tests -v
python detector.py
python detector.py --json
python detector.py --export-downloads
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
=== Aliasing Guard Report (Python Memory & Mutation Audit) ===
Scenarios: 5 | LEAKED: 2 | ISOLATED: 3

[ISOLATED] immutable_rebind (reassignment (int))
  shared_top_id=False | shared_nested=none | mutated=False
[LEAKED] list_direct_aliasing (direct assignment (=))
  shared_top_id=True | shared_nested=none | mutated=True
[ISOLATED] list_defensive_copy (shallow copy (.copy()))
  shared_top_id=False | shared_nested=none | mutated=False
[LEAKED] nested_shallow_copy_leak (shallow copy (.copy()))
  shared_top_id=False | shared_nested=root['permissions'] | mutated=True
[ISOLATED] nested_deepcopy_isolated (copy.deepcopy())
  shared_top_id=False | shared_nested=none | mutated=False
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Pure Python `stdlib` utility (`4/4` `unittest` passing). Future evolution can accept custom user JSON payloads to audit nested configuration trees on demand.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Evitar efeitos colaterais silenciosos quando listas ou dicionários aninhados em Python são passados por referência ou copiados de forma rasa. | Aplicar referências em memória (`id()`), mutáveis vs. imutáveis, cópia defensiva e I/O UTF-8 (**UNIVESP · COM120**). | CLI em Python puro (`stdlib`) com suíte `unittest` (4/4 passando) e exportação `--json` / Markdown. |

## Problema Real e Base Teórica

> Traduzindo **UNIVESP · COM120** (Algoritmos e Programação II) para qualidade de software prática, o Aliasing Guard audita **se uma operação vaza mutações para o objeto original por compartilhamento de referência ou permanece isolada**.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `detector.py` | Suíte de auditoria de referências/*aliasing*, scanner recursivo de `id()` e exportador CLI | `find_shared_mutable_paths, run_default_suite, export_report, main` |
| `tests/test_detector.py` | Testes unitários cobrindo detecção de vazamentos, isolamento, exportação UTF-8/LF e saída JSON | `TestAliasingGuard` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Suite["run_default_suite()"] --> Scan["id() e find_shared_mutable_paths()"]
    Scan --> Eval["Mutar Candidato e Comparar Estado"]
    Eval --> Out["Terminal / JSON / Relatório Markdown UTF-8"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Start["Executar Cenário"] --> TopID{"id() raiz compartilhado?"}
    TopID -- Sim --> Leak["LEAKED (Aliasing Direto)"]
    TopID -- Não --> Nested{"id() interno mutável compartilhado?"}
    Nested -- Sim --> Trap["LEAKED (Armadilha de Shallow Copy)"]
    Nested -- Não --> Mutated{"Original sofreu mutação?"}
    Mutated -- Sim --> Leak
    Mutated -- Não --> Safe["ISOLATED"]
```

## Contrato de Domínio e Guardrails

| Operação / Regra | Pré-condição | Efeito | Guardrail |
| :--- | :--- | :--- | :--- |
| `find_shared_mutable_paths(orig, cand)` | Estruturas aninhadas `dict`/`list`/`set` | Retorna caminhos exatos com mesmo `id()` | Captura vazamentos de cópia rasa em contêineres internos |
| `run_default_suite()` | Zero dependências externas | Executa 5 cenários de memória e *aliasing* | Separa reatribuição imutável, cópia rasa e `deepcopy` |
| `export_report(results, path, fmt)` | Caminho `.md` ou `.json` | Grava relatório via `with open(..., encoding="utf-8", newline="\n")` | Evita divergência `\r\n` entre Windows e Unix |

## Como Executar (Deploy Local)

```powershell
python -m unittest discover -s tests -v
python detector.py
python detector.py --json
python detector.py --export-downloads
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
=== Aliasing Guard Report (Python Memory & Mutation Audit) ===
Scenarios: 5 | LEAKED: 2 | ISOLATED: 3

[ISOLATED] immutable_rebind (reassignment (int))
  shared_top_id=False | shared_nested=none | mutated=False
[LEAKED] list_direct_aliasing (direct assignment (=))
  shared_top_id=True | shared_nested=none | mutated=True
[ISOLATED] list_defensive_copy (shallow copy (.copy()))
  shared_top_id=False | shared_nested=none | mutated=False
[LEAKED] nested_shallow_copy_leak (shallow copy (.copy()))
  shared_top_id=False | shared_nested=root['permissions'] | mutated=True
[ISOLATED] nested_deepcopy_isolated (copy.deepcopy())
  shared_top_id=False | shared_nested=none | mutated=False
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Utilitário em Python puro (`stdlib`) com `4/4` testes `unittest` passando. Pode evoluir para auditar arquivos JSON externos informados pelo usuário.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
