import socket

# Адрес и порт, к которому вы хотите подключиться
HOST = '192.168.70.159'  # Локальный хост
PORT = 5000         # Порт

# Функция для отправки XML сообщения подписки на события
def get_info_message(socet: socket):
    message = '<Message Type="GetProductInformation"/>'
    socket.sendall(message)
    data = socket.recv(1024)
    return data

# Создаем TCP-сокет
try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Подключаемся к серверу
        s.connect((HOST, PORT))
        print(f"Подключено к {HOST}:{PORT}")

        message = '<Message Type="GetProductInformation"/>'

        # Отправка данных в байтах, закодированных в UTF-8
        s.sendall(message.encode('utf-8'))
        print("Запрос отправлен.")

        # Получение ответа от сервера
        response = s.recv(18024)
        print("Ответ от сервера:")
        print(response.decode('utf-8'))


        # Цикл для приема данных в реальном времени
        while True:
            # Принимаем данные (максимум 1024 байта)
            data = s.recv(1024)
            if not data:
                # Если данных нет, значит соединение закрыто
                break
            # Декодируем данные из байтов и выводим их
            print(f"Получено: {data.decode('utf-8')}")
            

except ConnectionRefusedError:
    print(f"Не удалось подключиться к {HOST}:{PORT}. Убедитесь, что сервер запущен.")
except Exception as e:
    print(f"Произошла ошибка: {e}")