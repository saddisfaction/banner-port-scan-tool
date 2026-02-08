import socket
from concurrent.futures import ThreadPoolExecutor

target = input("Введите цель:")
ports_scan = range(1,1025)


def get_banner(s):
    try:
        s.send(b'Hello\r\n')
        banner = s.recv(1024).decode().strip()
        return banner
    except:
        return "Не удалось получить баннер"

def scan_port(port):
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(1.0)

    try:
        result = s.connect_ex((target,port))
        if result == 0:
            banner = get_banner(s)
            print(f"[+]Порт {port} открыт! | Баннер {banner}")
            with open("open_ports.txt","a") as file:
                file.write(f"Найдены открытые порты {target} -> {port}\n")
        s.close()
    except:
        pass

print(f"----Скан {target}------")
with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port,ports_scan)

print("-----Скан завершен---------")
