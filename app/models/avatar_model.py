from app import db
from datetime import datetime, timezone

class Avatar(db.Model):
    """
    Modelo de dados para representar um avatar gerado.
    """

    id = db.Column(db.Integer, primary_key=True)
    prompt = db.Column(db.String(300), nullable=False)
    file_path = db.Column(db.String(150), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'<Avatar {self.id}: {self.prompt[:30]}>'