"""
Corporate IT Diagnostic Tool
Translating Flowchart Logic into Python Sequential & Conditional Structures
"""
import time

def print_step(message):
    """Função auxiliar para simular o tempo de processamento de um fluxograma"""
    print(f"[>] {message}")
    time.sleep(0.6)

def main():
    print("=" * 50)
    print(" TECH CORP - IT DIAGNOSTIC CLI ".center(50, "="))
    print("=" * 50)
    
    # 1. Entrada de Dados (Input)
    system_name = input("Enter the system name or IP to diagnose: ")
    print_step(f"Starting diagnostic algorithm for {system_name}...")
    
    # 2. Estrutura Condicional (Decisão do Fluxograma: Sim/Não)
    is_online = input("Is the system responding to ping? (y/n): ").strip().lower()
    
    if is_online == 'y':
        print_step("System is online. Checking application status...")
        
        # Sub-fluxo de decisão
        app_status = input("Is the web application loading correctly? (y/n): ").strip().lower()
        if app_status == 'y':
            print("\n[+] Diagnostic Complete: System is fully operational.")
        else:
            print("\n[-] Error: Web server down. Action: Restart Apache/Nginx service.")
            
    else:
        print_step("System is offline. Checking power status...")
        
        # Sub-fluxo de decisão para o caminho negativo
        power_status = input("Is the server rack powered on? (y/n): ").strip().lower()
        if power_status == 'y':
            print("\n[-] Error: Network interface issue. Action: Check switch connections.")
        else:
            print("\n[-] Error: Power failure. Action: Check UPS and power cables.")
            
    print("=" * 50)

if __name__ == "__main__":
    main()