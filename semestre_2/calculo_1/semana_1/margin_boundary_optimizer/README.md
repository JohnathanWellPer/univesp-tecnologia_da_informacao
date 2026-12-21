<div align="center">
  <h1>Margin Boundary Optimizer</h1>
  <p>
    <em>Constrained Pricing Optimization &amp; Demand-Domain Boundary Auditor — Applied Calculus (UNIVESP · MCA501)</em><br>
    <em>Otimizador de Precificação com Restrição e Auditor de Fronteira de Domínio — Cálculo Aplicado (UNIVESP · MCA501)</em>
  </p>
  <p>
    <a href="https://docs.python.org/3/"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
    <a href="https://numpy.org/doc/"><img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" /></a>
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
| Avoid approving suboptimal or economically impossible prices when maximizing a profit curve without checking real demand boundaries. | Apply **UNIVESP · MCA501** functions, constraint substitution (`x = 2y`), valid domain (`0 ≤ y ≤ 150`), and vertex vs. boundary auditing. | Zero-`eval()` Python + NumPy CLI with `unittest` suite (5/5 passing, incl. Markdown/HTML hygiene) and `--json` / Markdown export. |

## Problem &amp; Applied Theory

> Translating the **UNIVESP · MCA501** (Calculus I) game-pricing challenge into a practical business decision auditor, Margin Boundary Optimizer reduces `L(x, y) = (150 - 0.5x)x + (270 - y)y - (400 - 0.5x - y)`<sup>2</sup> under `x = 2y` to `L(y) = -7y`<sup>2</sup>` + 2170y - 160000`, checks the non-negative demand boundary (`0 ≤ y ≤ 150`), and proves why **the algebraic vertex (`y = 155`, `L = 8175`) is infeasible (`q_gold = -5`)**, making the **boundary optimum (`y = 150, x = 300, L = 8000`)** the true feasible maximum — `+6125.00` above the candidate (`x = 250, y = 125, L = 1875`).

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `pricing_model.py` | Constrained profit model, exact quadratic reduction, domain calculator, and point auditor | `PricingModel, PointAudit, audit_point` |
| `optimizer.py` | Vectorized NumPy grid sweep, analytical optimum comparison, and Terminal/JSON/Markdown CLI | `run_optimization, export_report, main` |
| `tests/test_optimizer.py` | Unit tests verifying exact math, domain boundaries, CLI errors, and README/Markdown hygiene | `TestMarginBoundaryOptimizer` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Model["PricingModel (x = 2y)"] --> Domain["Valid Domain: 0 <= y <= 150"]
    Domain --> Grid["NumPy linspace Grid Sweep"]
    Domain --> Vertex["Analytical Vertex vs. Boundary Clamp"]
    Grid --> Report["Terminal / JSON / UTF-8 Markdown"]
    Vertex --> Report
```

</details>

## Operational Flow

```mermaid
flowchart TD
    Start["Audit Price Point (x, y)"] --> CheckC{"Satisfies x = 2y?"}
    CheckC -- No --> Bad["INFEASIBLE (Constraint Violated)"]
    CheckC -- Yes --> CheckD{"q_gold >= 0 and q_popular >= 0?"}
    CheckD -- No --> Neg["INFEASIBLE (Negative Demand)"]
    CheckD -- Yes --> Ok["FEASIBLE -> Compare Against Boundary Optimum (L = 8000)"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `PricingModel.valid_y_domain()` | Positive slopes and `price_ratio` | Returns feasible `[0.0, 150.0]` interval | Prevents negative prices or negative edition demand |
| `run_optimization(steps=1501)` | `steps >= 2`, non-negative candidate | Audits candidate, NumPy grid optimum, boundary optimum, and algebraic vertex | Exits with code `1` on invalid CLI inputs |
| `export_report(report, path, fmt)` | `.md` or `.json` target path | Writes UTF-8 output with LF line endings | Zero raw LaTeX and escaped table pipes |

## How to Run (Local Deploy)

```powershell
python -m unittest discover -s tests -v
python optimizer.py
python optimizer.py --json
python optimizer.py --export-downloads
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Reduced profit: L(y) = -7.00*y^2 + 2170.00*y + -160000.00
Valid domain  : 0.00 <= y <= 150.00 (0.00 <= x <= 300.00)
[FEASIBLE  ] candidate            x=250.00 y=125.00 q_g= 25.00 q_p=145.00 L=  1875.00 | OK
[FEASIBLE  ] grid_optimum         x=300.00 y=150.00 q_g=  0.00 q_p=120.00 L=  8000.00 | OK
[FEASIBLE  ] constrained_optimum  x=300.00 y=150.00 q_g=  0.00 q_p=120.00 L=  8000.00 | OK
[INFEASIBLE] unconstrained_vertex x=310.00 y=155.00 q_g= -5.00 q_p=115.00 L=  8175.00 | negative Gold demand (-5.00)
Profit gap (constrained optimum - candidate): +6125.00
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Pure Python + NumPy (`5/5` `unittest` passing). Can be extended with custom demand curves via JSON configuration files.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Evitar aprovar preços subótimos ou economicamente impossíveis ao maximizar lucro sem checar as fronteiras reais de demanda. | Aplicar funções, substituição de restrição (`x = 2y`), domínio válido (`0 ≤ y ≤ 150`) e auditoria vértice vs. fronteira (**UNIVESP · MCA501**). | CLI Python + NumPy sem `eval()` com suíte `unittest` (5/5 passando, incl. higiene Markdown/HTML) e exportação `--json` / Markdown. |

## Problema Real e Base Teórica

> Traduzindo o desafio de precificação de jogos de **UNIVESP · MCA501** (Cálculo I) em um auditor prático de decisão, o Margin Boundary Optimizer reduz `L(x, y) = (150 - 0.5x)x + (270 - y)y - (400 - 0.5x - y)`<sup>2</sup> sob `x = 2y` para `L(y) = -7y`<sup>2</sup>` + 2170y - 160000`, verifica a fronteira de demanda não negativa (`0 ≤ y ≤ 150`) e prova por que **o vértice algébrico (`y = 155`, `L = 8175`) é inviável (`q_gold = -5`)**, tornando a **fronteira (`y = 150, x = 300, L = 8000`)** o ótimo real factível — `+6125.00` acima do ponto candidato (`x = 250, y = 125, L = 1875`).

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `pricing_model.py` | Modelo de lucro restrito, redução quadrática exata, cálculo de domínio e auditor de pontos | `PricingModel, PointAudit, audit_point` |
| `optimizer.py` | Varredura vetorizada NumPy em grade, comparação analítica e CLI Terminal/JSON/Markdown | `run_optimization, export_report, main` |
| `tests/test_optimizer.py` | Testes unitários validando matemática exata, fronteiras, erros CLI e higiene README/Markdown | `TestMarginBoundaryOptimizer` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Model["PricingModel (x = 2y)"] --> Domain["Domínio Válido: 0 <= y <= 150"]
    Domain --> Grid["Varredura em Grade NumPy"]
    Domain --> Vertex["Vértice Analítico vs. Fronteira"]
    Grid --> Report["Terminal / JSON / Markdown UTF-8"]
    Vertex --> Report
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    Start["Auditar Preço (x, y)"] --> CheckC{"Atende x = 2y?"}
    CheckC -- Não --> Bad["INFEASIBLE (Restrição Violada)"]
    CheckC -- Sim --> CheckD{"q_gold >= 0 e q_popular >= 0?"}
    CheckD -- Não --> Neg["INFEASIBLE (Demanda Negativa)"]
    CheckD -- Sim --> Ok["FEASIBLE -> Comparar com Ótimo de Fronteira (L = 8000)"]
```

## Contrato de Domínio e Guardrails

| Operação / Regra | Pré-condição | Efeito | Guardrail |
| :--- | :--- | :--- | :--- |
| `PricingModel.valid_y_domain()` | Inclinações e `price_ratio` positivos | Retorna intervalo factível `[0.0, 150.0]` | Impede preços ou demandas negativas |
| `run_optimization(steps=1501)` | `steps >= 2`, candidato não negativo | Audita candidato, ótimo da grade, ótimo de fronteira e vértice algébrico | Encerra com código `1` em parâmetros inválidos |
| `export_report(report, path, fmt)` | Destino `.md` ou `.json` | Grava em UTF-8 com quebra de linha LF | Zero LaTeX cru e pipes escapados em tabelas |

## Como Executar (Deploy Local)

```powershell
python -m unittest discover -s tests -v
python optimizer.py
python optimizer.py --json
python optimizer.py --export-downloads
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Reduced profit: L(y) = -7.00*y^2 + 2170.00*y + -160000.00
Valid domain  : 0.00 <= y <= 150.00 (0.00 <= x <= 300.00)
[FEASIBLE  ] candidate            x=250.00 y=125.00 q_g= 25.00 q_p=145.00 L=  1875.00 | OK
[FEASIBLE  ] grid_optimum         x=300.00 y=150.00 q_g=  0.00 q_p=120.00 L=  8000.00 | OK
[FEASIBLE  ] constrained_optimum  x=300.00 y=150.00 q_g=  0.00 q_p=120.00 L=  8000.00 | OK
[INFEASIBLE] unconstrained_vertex x=310.00 y=155.00 q_g= -5.00 q_p=115.00 L=  8175.00 | negative Gold demand (-5.00)
Profit gap (constrained optimum - candidate): +6125.00
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Python + NumPy (`5/5` testes `unittest` passando). Pode evoluir para ler curvas de demanda customizadas via arquivo JSON.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
