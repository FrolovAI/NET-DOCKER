from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <h1>Оптимизированный Multi-stage Dockerfile!</h1>
    <p>Этот образ маленький и безопасный:</p>
    <ul>
        <li>Использует многостадийную сборку</li>
        <li>Работает от не-root пользователя</li>
        <li>Только необходимые зависимости</li>
        <li>Использует легкий alpine образ</li>
    </ul>
    '''

@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
