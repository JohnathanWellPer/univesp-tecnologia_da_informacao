"""
Corporate Network Simulator
Demonstrating TCP/IP Encapsulation and Demultiplexing
"""
import time

def print_layer(layer, action, payload):
    """Função auxiliar para imprimir o estado do pacote em cada camada do TCP/IP"""
    print(f"[{layer:^16}] {action:<18} -> {payload}")
    time.sleep(0.8)

def main():
    print("=" * 75)
    print(" TECH CORP - TCP/IP ENCAPSULATION SIMULATOR ".center(75, "="))
    print("=" * 75)
    
    # Entrada de Dados (Simulando o input do usuário na camada de Aplicação)
    message = input("Enter the message payload: ")
    dest_ip = input("Enter destination IP address (e.g., 192.168.0.10): ")
    
    print("\n" + "-" * 24 + " ENCAPSULATION (SENDER) " + "-" * 25)
    
    # 1. Camada de Aplicação (Mensagem)
    app_payload = f"[HTTP Data: '{message}']"
    print_layer("APPLICATION", "Format Data", app_payload)
    
    # 2. Camada de Transporte (Segmento - Adiciona porta e protocolo TCP)
    tcp_segment = f"[TCP Header | Port: 80] {app_payload}"
    print_layer("TRANSPORT", "Add TCP Header", tcp_segment)
    
    # 3. Camada de Internet (Datagrama - Adiciona IP de origem e destino)
    ip_datagram = f"[IP Header | Dest IP: {dest_ip}] {tcp_segment}"
    print_layer("INTERNET", "Add IP Header", ip_datagram)
    
    # 4. Camada de Acesso à Rede (Quadro - Adiciona MAC Address e FCS para checagem de erro)
    frame = f"[MAC Header] {ip_datagram} [FCS Footer]"
    print_layer("NETWORK ACCESS", "Add Frame & FCS", frame)
    
    print("\n" + "-" * 19 + " TRANSMITTING OVER PHYSICAL NETWORK " + "-" * 20)
    time.sleep(1.5)
    print(" " * 15 + ">>> 01010100 01000011 01010000 01001001 >>>")
    time.sleep(1.5)
    
    print("\n" + "-" * 23 + " DEMULTIPLEXING (RECEIVER) " + "-" * 23)
    
    # 4. Camada de Acesso à Rede (Remove o Quadro/Frame)
    print_layer("NETWORK ACCESS", "Verify FCS & Strip", ip_datagram)
    
    # 3. Camada de Internet (Remove o Cabeçalho IP)
    print_layer("INTERNET", "Strip IP Header", tcp_segment)
    
    # 2. Camada de Transporte (Remove o Cabeçalho TCP)
    print_layer("TRANSPORT", "Strip TCP Header", app_payload)
    
    # 1. Camada de Aplicação (Extrai a mensagem final)
    print_layer("APPLICATION", "Extract Message", f"Received: '{message}'")
    
    print("\n" + "=" * 75)
    print(" COMMUNICATION SUCCESSFUL ".center(75, "="))
    print("=" * 75 + "\n")

if __name__ == "__main__":
    main()