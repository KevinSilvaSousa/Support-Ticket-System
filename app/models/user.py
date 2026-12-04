from app.db.db import *

class User(db.Model):

    # tickets: chamados solicitados
    # assigned_tickets: chamados atribuídos
    # created_tickets: chamados registrados pelo usuário (ainda precisamos implementar)

    __tablename__ = 'users' # Boa prática para nomear a tabela explicitamente

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    
    # Tamanho suficiente para guardar um hash de senha (ex: scrypt ou bcrypt geram hashes longos)
    password = db.Column(db.String(255), nullable=False) 
    
    # Definindo tamanho da string e uma string válida como padrão (ex: 'usuario')
    role = db.Column(db.String(50), nullable=False, default='user')
    
    # Pode usar Text se forem muitas permissões, ou String com tamanho definido
    permissions = db.Column(db.String(250), nullable=False, default='basic')
    tickets = db.relationship("Ticket", back_populates="requester")

    # user.assigned_tickets: retorna os chamados atribuídos àquele usuário.
    assigned_tickets = db.relationship("Ticket", back_populates="assigned_to")

    def __repr__(self):
        return f'<User {self.name}>'