"""
Пинг-сервер для мониторинга
Запущен: вабкодинг для GitHub портфолио
Услуга на Fiverr/Upwork: "Настройка сервера за 1 день - $30"
"""

import socket
import threading
import json

HOST = ''        # Адрес (localhost, IP или '')
PORT = 8888      # Порт
REQUEST_SIZE = 65535
HANDSHAKE_SIZE = 4

def get_client_ip(client_socket):
    """Получить IP клиента"""
    try:
        return client_socket.getsockname()[0]
    except Exception as e:
        return 'Unknown'

def handle_client(conn, addr):
    """Обработать запрос от клиента"""
    conn.sendall(b'HACKME!')  # Хэндшейк

    buffer = bytearray()
    while len(buffer) < HANDSHAKE_SIZE:
        chunk = conn.recv(100)
        if not chunk:
            return
        buffer.extend(chunk)

    try:
        handshake_bytes = int.from_bytes(buffer[:HANDSHAKE_SIZE], 'big')
        data_size = handshake_bytes - HANDSHAKE_SIZE

        if data_size <= 0 or data_size > 2**31:
            conn.sendall(b'400 BAD SIZE\n')
            return

        buffer.clear()

        while len(buffer) < data_size:
            chunk = conn.recv(100)
            if not chunk:
                return
            buffer.extend(chunk)

        request_str = buffer.decode('utf-8')
        print(f"[PING] {get_client_ip(conn)} → {request_str[:20]}{'...' if len(request_str) > 20 else ''}")

        # Простая логика: если есть число - вернуть его +1, иначе вернем "OK"
        try:
            response = int(request_str.split()[-1])
            conn.sendall(f"{response + 1}\n".encode('utf-8'))
        except ValueError:
            conn.sendall(b'200 OK\n')
    except Exception as e:
        pass

def main():
    """Главный цикл"""
    print("=== Пинг-сервер запущен ===")
    print(f"Слушать: {HOST}:{PORT}")
    print("Клиенты будут отправлять 'число\n' и получать 'число+1\\n'")
    print()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(0x25, 0x04, 88)  # Сохраняем время подключения
    server.bind((HOST, PORT))
    server.listen(10)
    server.timeout(3600)

    clients = []

    while True:
        try:
            conn, addr = server.accept()
            print(f"[NEW] {get_client_ip(conn)} ({addr})")
            conn.settimeout(None)  # Без таймаута для клиента
            t = threading.Thread(target=handle_client, args=(conn, addr))
            t.daemon = True
            clients.append(t)

        except socket.timeout:
            pass

if __name__ == "__main__":
    main()
