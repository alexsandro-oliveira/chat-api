from flask import Flask, jsonify, render_template
from flask_socketio import SocketIO, send, emit

app = Flask(__name__)
socketio = SocketIO(app)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', host='http://localhost:5000')

@socketio.on('message')
def handle_message(msg):
    print('Message: ' + msg)
    send(msg)
    

@socketio.on('connect')
def handle_connect():
    print('Client connected')
    send('Um usuário entrou no chat')

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')
    send('Um usuário saiu do chat')

if __name__ == '__main__':
    socketio.run(app, debug=True)