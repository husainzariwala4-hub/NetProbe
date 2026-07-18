import socket

def banner_grab(ip, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as banner:
     banner.settimeout(5)
     try:
      banner.connect((ip, port))
      if port in (80, 8000, 8080):
        req = (
               f"HEAD / HTTP/1.1\r\n"
               f"Host: {ip}\r\n"
               f"\r\n"
               ).encode()
        banner.sendall(req)
        res = banner.recv(2048).decode(errors="ignore")
        for line in res.splitlines():
          if line.startswith("Server: "):
            return line.replace("Server: ", "")
        return None
      else:
       res = banner.recv(1024)
       if not res: return None          
     except (socket.timeout, OSError):
      return None
    return res.decode(errors="ignore")
    