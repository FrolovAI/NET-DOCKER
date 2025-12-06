from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <h1>Плохой Dockerfile работает!</h1>
    <p>Этот образ слишком большой и не оптимизирован</p>
    <ul>
        <li>Установлены ненужные пакеты</li>
        <li>Работает от root</li>
        <li>Нет многостадийной сборки</li>
    </ul>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
