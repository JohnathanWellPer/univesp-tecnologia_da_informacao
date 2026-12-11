<div align="center">
  <h1>TCP/IP Encapsulator</h1>
  <p>
    <em>Multi-Layer Packet Encapsulation &amp; Demultiplexing Simulator — Applied Networking (UNIVESP · COM130)</em><br>
    <em>Simulador de Encapsulamento e Desmultiplexagem TCP/IP — Redes Aplicadas (UNIVESP · COM130)</em>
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
| Make invisible TCP/IP header wrapping and unwrapping concrete for network troubleshooting. | Apply **UNIVESP · COM130** 4-layer TCP/IP model (`HTTP -> TCP -> IP -> Frame`) in Python. | Interactive CLI tracing exact header addition on send and reverse stripping on receive. |

## Problem &amp; Applied Theory

> Turning **UNIVESP · COM130** (Internet & Web Fundamentals) into an interactive engineering visualizer, TCP/IP Encapsulator simulates **how an application payload travels down the sender stack and gets unwrapped in reverse order at the destination**.

## Architecture &amp; Tech X-Ray

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `simulator.py` | Layer printer and progressive encapsulation/decapsulation loop | `print_layer, main` |

<details>
<summary><strong>Tech X-Ray — Execution &amp; Component Flow (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Payload["User Payload"] --> Down["Encapsulate: HTTP -> TCP -> IP -> Frame"]
    Down --> Wire["Simulated Link"]
    Wire --> Up["Decapsulate: Frame -> IP -> TCP -> HTTP"]
```

</details>

## Operational Flow

```mermaid
flowchart TD
    In["Enter Message"] --> L4["Add HTTP Header"]
    L4 --> L3["Add TCP Ports & Seq"]
    L3 --> L2["Add IPv4 Src/Dst"]
    L2 --> L1["Add Ethernet MAC + FCS"]
    L1 --> Rev["Reverse unwrap at destination"]
```

## Domain Contract &amp; Guardrails

| Operation / Rule | Precondition | Effect | Guardrail |
| :--- | :--- | :--- | :--- |
| `print_layer(name, data)` | Layer label and payload | Formats step-by-step stack trace | Preserves readable packet hierarchy |
| `main()` | Non-empty message input | Executes full down/up stack traversal | Guarantees symmetric header removal |

## How to Run (Local Deploy)

```powershell
python simulator.py
```

<details>
<summary><strong>Verified Local Behavior</strong></summary>

```text
Prints progressive HTTP/TCP/IP/Ethernet encapsulation and symmetric reverse decapsulation.
```

</details>

> [!NOTE]
> **Scope &amp; Evolution:** Pure Python `stdlib`. Natural evolution includes unit tests verifying payload integrity after round-trip traversal.

<br/><hr/><br/>

<div id="portuguese"></div>

## Resumo de Engenharia

| 01 / Dor Operacional | 02 / Teoria Aplicada | 03 / Verificação e Qualidade |
| :--- | :--- | :--- |
| Tornar visível o encapsulamento de cabeçalhos TCP/IP para diagnóstico de redes. | Aplicar o modelo TCP/IP em 4 camadas (**UNIVESP · COM130**: `HTTP -> TCP -> IP -> Frame`) em Python. | CLI interativa exibindo adição progressiva no envio e remoção reversa na recepção. |

## Problema Real e Base Teórica

> Transformando **UNIVESP · COM130** (Fundamentos de Internet e Web) em visualizador prático, o TCP/IP Encapsulator simula **como uma carga de aplicação desce a pilha no transmissor e tem seus cabeçalhos removidos na ordem inversa no destino**.

## Arquitetura &amp; Raio-X Técnico

| Módulo | Responsabilidade | Símbolos Principais |
| :--- | :--- | :--- |
| `simulator.py` | Impressão por camada e ciclo progressivo de encapsulamento/desencapsulamento | `print_layer, main` |

<details>
<summary><strong>Raio-X Técnico — Fluxo de Execução e Componentes (Mermaid)</strong></summary>

```mermaid
flowchart LR
    Payload["Dados do Usuário"] --> Down["Encapsular: HTTP -> TCP -> IP -> Frame"]
    Down --> Wire["Meio Físico Simulado"]
    Wire --> Up["Desencapsular: Frame -> IP -> TCP -> HTTP"]
```

</details>

## Fluxo Operacional

```mermaid
flowchart TD
    In["Inserir Mensagem"] --> L4["Adicionar Cabeçalho HTTP"]
    L4 --> L3["Adicionar Portas TCP e Seq"]
    L3 --> L2["Adicionar IPv4 Origem/Destino"]
    L2 --> L1["Adicionar Quadro MAC + FCS"]
    L1 --> Rev["Remoção reversa no destino"]
```

## Contrato de Domínio e Travas

| Operação / Regra | Pré-condição | Efeito | Trava (`Guardrail`) |
| :--- | :--- | :--- | :--- |
| `print_layer(name, data)` | Nome da camada e carga | Formata rastro passo a passo | Mantém hierarquia legível do pacote |
| `main()` | Mensagem não vazia | Executa descida e subida completas na pilha | Garante remoção simétrica de cabeçalhos |

## Como Executar (Deploy Local)

```powershell
python simulator.py
```

<details>
<summary><strong>Comportamento Local Verificado</strong></summary>

```text
Exibe encapsulamento progressivo HTTP/TCP/IP/Ethernet e desencapsulamento simétrico reverso.
```

</details>

> [!NOTE]
> **Escopo e Evolução:** Python puro (`stdlib`). Pode evoluir com testes `unittest` validando integridade do payload no ciclo completo.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return_to_UNIVESP_Root" />
  </a>
  <a href="https://johnathanpereira.com.br/">
    <img src="https://img.shields.io/badge/Official_Portfolio-0044FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Portfolio" />
  </a>
</div>
