from flask import Flask
from app.db.db import db

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///support_ticket_system'

# Agora sim, inicializa o banco com o app
db.init_app(app)

if __name__ == "__main__":
    app.run()