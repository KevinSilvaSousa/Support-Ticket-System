#Representa um chamado de suporte.

# importar db
from app.db.db import *

# importa os enums
from app.enums.ticket.ticket_priority import TicketPriority
from app.enums.ticket.ticket_status import TicketStatus

# importa as bibliotecas Python
from datetime import datetime, timezone

class Ticket(db.Model):

    __tablename__ = "ticket"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column (db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    priority = db.Enum(TicketPriority, nullable=False)
    status = db.Enum(TicketStatus, nullable=False)
    creation_date = db.Column(db.DateTime(timezone=True),default= lambda: datetime.now(timezone.utc))
    requester = db.relationship("User", back_populates="tickets") # permite acessar os dados do db
    requester_id = db.Column(db.Integer, db.ForeignKey("users.id")) # A coluna fisica. Vai guardar o id correspondente
    categoria = db.Column(db.String(100), nullable=False)
    tecnico_responsavel = 

Solicitante
Criador