# 💬 Chat em Tempo Real - Flask & Socket.IO

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.3.0-green.svg)
![Socket.IO](https://img.shields.io/badge/Socket.IO-5.3.6-black.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)


## 📋 Sobre o Projeto

Este é um projeto educacional que demonstra a implementação de um chat em tempo real utilizando Python com Flask e WebSocket. O objetivo principal é compreender como funciona a comunicação bidirecional entre cliente e servidor através de WebSockets.

### 🎯 Objetivos de Aprendizado

- Entender o funcionamento do protocolo WebSocket
- Implementar comunicação em tempo real com Socket.IO
- Construir uma aplicação Flask básica

## ✨ Funcionalidades

- ✅ Envio e recebimento de mensagens em tempo real
- ✅ Notificações quando usuários entram ou saem do chat
- ✅ Interface responsiva e intuitiva
- ✅ Auto-scroll automático para novas mensagens
- ✅ Validação de mensagens vazias

## 🚀 Tecnologias Utilizadas

- **[Python 3.8+](https://www.python.org/)** - Linguagem de programação
- **[Flask 2.3.0](https://flask.palletsprojects.com/)** - Framework web minimalista
- **[Flask-SocketIO 5.3.6](https://flask-socketio.readthedocs.io/)** - Extensão para WebSocket
- **[Socket.IO](https://socket.io/)** - Biblioteca JavaScript para comunicação em tempo real
- **HTML5 & CSS3** - Estrutura e estilização
- **JavaScript** - Lógica do cliente

## 📁 Estrutura do Projeto

```
chat-api/
│
├── app.py                  # Aplicação principal Flask
├── requirements.txt        # Dependências do projeto
│
├── static/
│   ├── css/
│   │   └── styles.css     # Estilos da aplicação
│   └── js/
│       └── chat.js        # Lógica JavaScript (se aplicável)
│
└── templates/
    ├── index.html         # Interface do chat
    └── index2.html        # Template alternativo
```

## 🔧 Pré-requisitos

Antes de começar, você precisará ter instalado em sua máquina:

- [Python 3.8+](https://www.python.org/downloads/)
- [pip](https://pip.pypa.io/en/stable/installation/) (gerenciador de pacotes Python)
- [Git](https://git-scm.com/) (opcional, para clonar o repositório)

## ⚙️ Instalação e Configuração

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/chat-api.git
cd chat-api
```

### 2. Crie um ambiente virtual (recomendado)

```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute a aplicação

```bash
python app.py
```

A aplicação estará disponível em: **http://localhost:5000**

## 🎮 Como Usar

1. Abra o navegador e acesse `http://localhost:5000`
2. Digite sua mensagem no campo de texto
3. Clique em "Enviar" ou pressione Enter
4. Para testar em tempo real, abra outra aba ou janela do navegador
5. As mensagens aparecerão instantaneamente em todas as janelas conectadas!

## 📚 Conceitos Aprendidos

### WebSocket vs HTTP

- **HTTP**: Comunicação unidirecional (cliente solicita → servidor responde)
- **WebSocket**: Comunicação bidirecional persistente (ambos podem enviar dados a qualquer momento)

### Socket.IO

O Socket.IO facilita a implementação de WebSockets, oferecendo:
- Reconexão automática
- Fallback para outras tecnologias quando WebSocket não está disponível
- Broadcasting (envio de mensagens para múltiplos clientes)
- Sistema de eventos customizados

### Eventos Principais

```python
# Backend (Flask)
@socketio.on('message')      # Recebe mensagens do cliente
@socketio.on('connect')      # Cliente conectado
@socketio.on('disconnect')   # Cliente desconectado
```

```javascript
// Frontend (JavaScript)
socket.emit('message', msg)  // Envia mensagem para o servidor
socket.on('message', callback) // Recebe mensagens do servidor
```

## 🛠️ Personalizações Futuras

Algumas ideias para expandir este projeto:

- [ ] Adicionar sistema de autenticação de usuários
- [ ] Implementar salas de chat separadas
- [ ] Salvar histórico de mensagens em banco de dados
- [ ] Adicionar suporte para emojis e imagens
- [ ] Implementar indicador "está digitando..."
- [ ] Adicionar notificações desktop
- [ ] Criar sistema de moderação
- [ ] Implementar chat privado entre usuários

## 📝 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e distribuir como desejar.

## 👨‍💻 Autor

Desenvolvido como projeto de estudo para aprendizado de Python, Flask e comunicação em tempo real.

---

## 📖 Recursos de Aprendizado

- [Rocketseat](https://www.rocketseat.com.br/)
- [Documentação oficial do Flask](https://flask.palletsprojects.com/)
- [Documentação do Flask-SocketIO](https://flask-socketio.readthedocs.io/)
- [Socket.IO Documentation](https://socket.io/docs/)
- [Tutorial de WebSockets](https://developer.mozilla.org/pt-BR/docs/Web/API/WebSocket)

## 🤝 Contribuições

Como este é um projeto de estudo, contribuições, sugestões e feedbacks são muito bem-vindos! Sinta-se à vontade para:

1. Fazer um Fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abrir um Pull Request

---

<div align="center">
  <p>Feito com ❤️ e muito ☕ durante os estudos</p>
  <p>⭐ Se este projeto te ajudou, considere dar uma estrela!</p>
</div>
