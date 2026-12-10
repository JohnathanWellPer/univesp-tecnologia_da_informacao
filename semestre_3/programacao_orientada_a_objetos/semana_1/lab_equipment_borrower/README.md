<div align="center">
  <h1>Lab Equipment Borrower</h1>
  <p>
    <em>Technical Equipment Loan Manager | UNIVESP - COM230</em><br>
    <em>Gerenciador de Empréstimo de Equipamentos Técnicos | UNIVESP - COM230</em>
  </p>
  <p>
    <b>Choose your language:</b><br>
    <b>Escolha seu idioma:</b><br>
    <a href="#english">English</a> | <a href="#portuguese">Português</a>
  </p>
</div>

<br/>

<div align="center">
  <h3>Tech Stack &amp; Tools<br>Tecnologias &amp; Ferramentas</h3>
  <img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows" />
  <img src="https://img.shields.io/badge/Google%20Chrome-4285F4?style=for-the-badge&logo=GoogleChrome&logoColor=white" alt="Google Chrome" />
  <img src="https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  <img src="https://img.shields.io/badge/GitHub%20CLI-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub CLI" />
  <img src="https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white" alt="Markdown" />
  <img src="https://img.shields.io/badge/Windows%20Terminal-4D4D4D?style=for-the-badge&logo=windows-terminal&logoColor=white" alt="Windows Terminal" />
  <img src="https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white" alt="PowerShell" />
  <img src="https://img.shields.io/badge/Antigravity_App-0F172A?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Antigravity App" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
</div>

<br/>
<hr/>
<br/>

<div id="english"></div>

## Study Context

> Built as a practical Object-Oriented Programming (OOP) project for **UNIVESP - COM230**. It applies foundational OOP concepts — classes, object identity, state encapsulation, and validated property getters/setters — to a real-world technical laboratory and field-support equipment loan workflow.

<br/>

## The Application

**Lab Equipment Borrower** is a lightweight Python CLI and domain library (`Equipment` and `LoanRegistry`) that manages the checkout and return lifecycle of technical equipment (such as multimeters, oscilloscopes, and diagnostic tools). Instead of allowing unrestricted attribute mutation, every state transition is guarded inside encapsulated methods and validated properties.

<br/>

## Business Rules (Applied Logic)

1. **Encapsulated State & Validated Properties:** Internal attributes (`_asset_code`, `_available`, `_borrower`, `_condition`) are protected from direct external corruption, exposing read-only `@property` getters and a validated `condition` setter (`ok`, `maintenance`, `damaged`).
2. **Checkout Guardrails:** An asset can only be borrowed when it is currently available, its condition is `ok`, and a non-empty borrower name is provided; duplicate checkouts and loans of damaged/maintenance items are blocked with explicit `ValueError` exceptions.
3. **Controlled Return & Registry Integrity:** Returning an asset clears the active borrower, restores availability, and optionally updates equipment condition, while `LoanRegistry` prevents duplicate asset codes and tracks available vs. borrowed inventory.

<br/>

## How to Run (Local Deploy)

1. Open Windows Terminal or PowerShell.
2. Navigate to the `lab_equipment_borrower` directory.
3. Run the deterministic demo with `python cli.py --demo` (or `python cli.py` for interactive mode).
4. Execute the unit test suite with `python -m unittest discover -s tests -v`.

<br/>
<hr/>
<br/>

<div id="portuguese"></div>

## Contexto do Estudo

> Desenvolvido como projeto prático de Programação Orientada a Objetos (POO) para **UNIVESP - COM230**. O projeto aplica os fundamentos de POO — classes, identidade de objetos, encapsulamento de estado e getters/setters com validação — a um fluxo real de empréstimo de equipamentos técnicos de laboratório e suporte.

<br/>

## A Aplicação

O **Lab Equipment Borrower** é uma biblioteca de domínio e CLI leve em Python (`Equipment` e `LoanRegistry`) que gerencia o ciclo de retirada e devolução de equipamentos técnicos (como multímetros, osciloscópios e ferramentas de diagnóstico). Em vez de permitir alteração livre de atributos, cada transição de estado é protegida por métodos encapsulados e propriedades validadas.

<br/>

## Regras de Negócio (Lógica Aplicada)

1. **Estado Encapsulado e Propriedades Validadas:** Atributos internos (`_asset_code`, `_available`, `_borrower`, `_condition`) ficam protegidos contra alterações diretas indevidas, expondo getters `@property` somente leitura e um setter validado para `condition` (`ok`, `maintenance`, `damaged`).
2. **Travas de Retirada:** Um equipamento só pode ser emprestado quando está disponível, em condição `ok` e com nome de responsável não vazio; empréstimos duplicados ou de itens em manutenção/danificados são bloqueados com `ValueError`.
3. **Devolução Controlada e Integridade do Registro:** A devolução limpa o responsável atual, restaura a disponibilidade e permite atualizar a condição do item, enquanto `LoanRegistry` impede códigos patrimoniais duplicados e separa itens disponíveis dos emprestados.

<br/>

## Como Executar (Deploy Local)

1. Abra o Windows Terminal ou o PowerShell.
2. Navegue até o diretório `lab_equipment_borrower`.
3. Execute a demonstração determinística com `python cli.py --demo` (ou `python cli.py` para o modo interativo).
4. Rode a suíte de testes unitários com `python -m unittest discover -s tests -v`.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return to Root" />
  </a>
</div>
