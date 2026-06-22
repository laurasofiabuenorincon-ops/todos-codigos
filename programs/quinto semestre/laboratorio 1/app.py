from flask import Flask
import datetime

app = Flask(__name__)

@app.route('/ping')
def ping():
    now = datetime.datetime.now()
    with open('logs/app.log', 'a') as f:
        f.write(f'Ping recibido en: {now}\n')
    return 'Ping recibido\n'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)