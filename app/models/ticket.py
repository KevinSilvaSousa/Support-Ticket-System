#Representa um chamado de suporte.

# Importa as Entidades
from user import User

# importar db
from app.db.db import *

# importa os enums
from app.enums.ticket.ticket_priority import TicketPriority
from app.enums.ticket.ticket_status import TicketStatus

# importa as bibliotecas Python
from datetime import datetime, timezone

class Ticket(db.Model):

    #requester (solicitante): pessoa que necessita do atendimento.
    #created_by (pessoa que registrou o chamado): pessoa que registrou o chamado no sistema.
    #assigned_to(técnico responsável): técnico responsável pelo atendimento.

    __tablename__ = "ticket"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column (db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    priority = db.Enum(TicketPriority, nullable=False)
    status = db.Enum(TicketStatus, nullable=False)
    creation_date = db.Column(db.DateTime(timezone=True),default= lambda: datetime.now(timezone.utc))
    requester = db.relationship("User", foreign_keys="requester_id", back_populates="tickets") # permite acessar os dados do db
    requester_id = db.Column(db.Integer, db.ForeignKey("users.id")) # A coluna fisica. Vai guardar o id correspondente
    categoria = db.Column(db.String(100), nullable=False)

    # ticket.assigned_to: retorna o usuário responsável pelo chamado.
    assigned_to = db.relationship(foreign_keys="assigned_to_id", back_populates="")

