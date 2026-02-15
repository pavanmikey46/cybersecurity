import socket
for i in range(3000, 10000):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    target = input("What you want to scan?: ")
    t = socket.gethostbyname(target)
    print("Starting scan on host: ", t)
    def port_scan(port):
        try:
            s.connect((t, port))
            return True
        except:
            return False
    if port_scan(i):
        print('port', i, 'is open')
    else:
        print('port', i, 'is closed')
