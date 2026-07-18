import socket
import ipaddress
import time
from concurrent.futures import ThreadPoolExecutor
import itertools
from banner import banner_grab
from exporter import export_csv
from ports import COMMON_PORTS, PORT_RISK_LEVELS
from colorama import init, Fore, Back, Style
init(autoreset=True)

def get_valid_ip():
    while True:
     try:
         ip = input("Please enter thr ip address: ")
         ipaddress.ip_address(ip)
         print("--Valid--")
         break
     except ValueError:
         print("--Invalid--")
         print("Enter a valid ip address")
         continue   
    return ip

def get_valid_port():
    while True:
        try:
         start_port = int(input("Enter the starting port: "))
         end_port = int(input("Enter the end port: "))
         if 1<=start_port<=65535 and 1<=end_port<=65535 and start_port<=end_port:
            break
         print("Invalid ports, please try again")
         continue
        except ValueError:
           print("Please enter a valid port number:")
           continue
    return start_port, end_port

def scan_port(ip, port):
   scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   scanner.settimeout(3)
   result = scanner.connect_ex((ip, port))
   scanner.close()
   return result == 0
      
def status_color(status):
    if status == "Open":
         color = Fore.GREEN
    else: color = Fore.RED
    status = f'{status:<10}'
    colored_status = color + status + Style.RESET_ALL
    return colored_status

def risk_color(risk):
   if risk == "Low":
      color = Fore.GREEN
   elif risk == "Medium":
      color = Fore.YELLOW
   elif risk == "High":
      color = Fore.ORANGE
   elif risk == "Critical":
      color = Fore.RED
   else: color = Fore.WHITE
   risk = f'{risk:<10}'
   colored_risk = color + risk + Style.RESET_ALL
   return colored_risk



def main():

   print("""========================================================================
                           MULTITHREADED PORT SCANNER
========================================================================
""")
   open_port_info = []
   ip = get_valid_ip()
   start_port, end_port = get_valid_port()
   start_time = time.perf_counter()
   ports = range(start_port, end_port+1)
   with ThreadPoolExecutor(max_workers=100) as executor:
    results = executor.map(scan_port, itertools.repeat(ip), ports)
   for port, result in zip(ports, results):
      if result:
         print(f'Port {port} {Fore.GREEN}Open')
         banner = banner_grab(ip, port)
         service = COMMON_PORTS.get(port, "Unknown")
         risk = PORT_RISK_LEVELS.get(port, "Unknown")
         open_port_info.append({
            "Port" : port,
            "Service": service,
            "Risk": risk,
            "Status" : "Open",
            "Banner" : banner if banner else "No banner"
         })
      else:
         print(f'Port {port} {Fore.RED}Closed')
         service = COMMON_PORTS.get(port, "Unknown")
         risk = PORT_RISK_LEVELS.get(port, "Unknown")
         open_port_info.append({
            "Port" : port,
            "Service": service,
            "Risk": risk,
            "Status" : "Closed",
            "Banner" : "No banner"
         })



   export_csv(open_port_info)
   end_time = time.perf_counter()

   print(f'{"Port":<10}{"Service":<10}{"Risk":<10}{"Status":<10}{"Banner":<10}')
   print("-----------------------------------------------------   ")
   for eli in open_port_info:

      colored_status =status_color(eli["Status"])
      colored_risk = risk_color(eli["Risk"])

      print(f'{eli["Port"]:<10}{eli["Service"]:<10}{colored_risk:<10}{colored_status:<10}{eli["Banner"]:<10}')
      
   print(f"Scan completed in: {end_time - start_time:.2f} seconds")
   print("Results copied to Ports.csv")
   

if __name__ == "__main__":
   main()

      
       
