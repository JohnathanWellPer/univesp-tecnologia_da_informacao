<div align="center">
  <h1>TCP/IP Encapsulator</h1>
  <p>
    <em>Network Communication Simulator | UNIVESP - COM130</em><br>
    <em>Simulador de Comunicação de Redes | UNIVESP - COM130</em>
  </p>
  <p>
    <b>Choose your language:</b><br>
    <b>Escolha seu idioma:</b><br>
    <a href="#english">English</a> | <a href="#portuguese">Português</a>
  </p>
</div>

<br/>

<div align="center">
  <h3>Tech Stack & Tools<br>Tecnologias & Ferramentas</h3>
  <img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows" />
  <img src="https://img.shields.io/badge/Google%20Chrome-4285F4?style=for-the-badge&logo=GoogleChrome&logoColor=white" alt="Google Chrome" />
  <img src="https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  <img src="https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white" alt="Markdown" />
  <img src="https://img.shields.io/badge/Windows%20Terminal-4D4D4D?style=for-the-badge&logo=windows-terminal&logoColor=white" alt="Windows Terminal" />
  <img src="https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white" alt="PowerShell" />
  <img src="https://img.shields.io/badge/Antigravity_(agy)-012456?style=for-the-badge&logo=powershell&logoColor=white" alt="Antigravity" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Notepad++-90E59A?style=for-the-badge&logo=notepadplusplus&logoColor=black" alt="Notepad++" />
</div>

<br/>
<hr/>
<br/>

<div id="english"></div>

## Study Context

> This project bridges the gap between theoretical networking models and practical software engineering. Instead of abstractly studying the OSI or TCP/IP reference models, this application provides a programmatic visualization of how data travels across a network. It demonstrates the complete lifecycle of a packet, from data generation at the Application layer to binary transmission and receiver-side demultiplexing.

<br/>

## The Application

The "TCP/IP Encapsulator" is a Python-based Command Line Interface (CLI) that simulates the data transmission process between two network hosts. By inputting a message and a destination IP address, the user can observe the real-time encapsulation of headers (TCP, IP, MAC) as the data moves down the network stack, and its subsequent demultiplexing upon arrival.

<br/>

## Business Rules (Applied Logic)

1. **Multi-Layer Encapsulation:** The script mimics the TCP/IP architectural model by progressively appending specific headers to the payload. The data is formatted as an HTTP payload, wrapped into a TCP segment, encapsulated into an IP datagram, and finally enclosed in a Network Access frame.
2. **Reverse Demultiplexing:** Upon simulated network transmission, the algorithm reverses the process, sequentially stripping the Frame, IP, and TCP headers to deliver the raw, uncorrupted message to the target application layer.

<br/>

## How to Run (Local Deploy)

1. Open Windows Terminal or PowerShell.
2. Clone this repository to your local environment.
3. Navigate to the `tcp_ip_encapsulator` directory.
4. Execute the script by running `python simulator.py`.
5. Enter a custom message and a destination IP address when prompted to watch the simulation.

<br/>
<hr/>
<br/>

<div id="portuguese"></div>

## Contexto do Estudo

> Este projeto preenche a lacuna entre modelos teóricos de redes e a engenharia de software prática. Em vez de estudar abstratamente os modelos de referência OSI ou TCP/IP, esta aplicação fornece uma visualização programática de como os dados viajam através de uma rede. O script demonstra o ciclo de vida completo de um pacote, desde a geração de dados na camada de Aplicação até a transmissão binária e a desmultiplexagem no lado do receptor.

<br/>

## A Aplicação

O "TCP/IP Encapsulator" é uma Interface de Linha de Comando (CLI) em Python que simula o processo de transmissão de dados entre dois hosts de rede. Ao inserir uma mensagem e um endereço IP de destino, o usuário pode observar em tempo real o encapsulamento de cabeçalhos (TCP, IP, MAC) à medida que os dados descem pela pilha de rede, e sua subsequente desmultiplexagem na chegada.

<br/>

## Regras de Negócio (Lógica Aplicada)

1. **Encapsulamento em Múltiplas Camadas:** O script imita o modelo arquitetural TCP/IP anexando progressivamente cabeçalhos específicos ao payload. Os dados são formatados como um payload HTTP, envolvidos em um segmento TCP, encapsulados em um datagrama IP e, finalmente, empacotados em um quadro de Acesso à Rede (Frame).
2. **Desmultiplexagem Reversa:** Após a transmissão simulada na rede, o algoritmo reverte o processo, removendo sequencialmente os cabeçalhos de Quadro (Frame), IP e TCP para entregar a mensagem bruta e não corrompida à camada de aplicação de destino.

<br/>

## Como Executar (Deploy Local)

1. Abra o Windows Terminal ou o PowerShell.
2. Faça o clone deste repositório para o seu ambiente local.
3. Navegue até o diretório `tcp_ip_encapsulator`.
4. Execute o script rodando `python simulator.py`.
5. Insira uma mensagem customizada e um endereço IP de destino quando solicitado para assistir à simulação.

<br/>

<div align="center">
  <a href="https://github.com/JohnathanWellPer/univesp-tecnologia_da_informacao">
    <img src="https://img.shields.io/badge/Return_to_UNIVESP_Root-D13239?style=for-the-badge&logo=github&logoColor=white" alt="Return to Root" />
  </a>
</div>
