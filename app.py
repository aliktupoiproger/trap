from flask import Flask, request
import datetime

app = Flask(__name__)

# Здесь хранятся логи
logs_list = []

@app.route('/')
def index():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    user_agent = request.headers.get('User-Agent')
    time_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Сохраняем данные
    logs_list.append(f"[{time_now}] IP: {ip} | Устройство: {user_agent}")
    
    # Текст, который увидит он
    return "Я не хочу с тобой воевать. Удали мои фото, и мы забудем друг друга."

@app.route('/admin')
def admin():
    # Секретная страница для тебя
    if not logs_list:
        return "<h3>Пока никто не заходил. Жди.</h3>"
    
    result = "<h3>🚨 Логи посещений:</h3><ul>"
    for log in logs_list:
        result += f"<li>{log}</li>"
    result += "</ul>"
    return result

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
