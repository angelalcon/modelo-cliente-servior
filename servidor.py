import socket

# Configuración del servidor
HOST = '127.0.0.1'  # Dirección IP local
PORT = 65432        # Puerto a escuchar

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.bind((HOST, PORT))
    servidor.listen()
    print(f"Servidor escuchando en {HOST}:{PORT}")
    
    conn, addr = servidor.accept()
    with conn:
        print(f"Conectado por {addr}")
        while True:
            datos = conn.recv(1024)
            if not datos:
                break
            print(f"Recibido: {datos.decode()}")
            # Enviar respuesta
            conn.sendall(b'Hola, cliente!')
