from app import db
from datetime import datetime


class Document(db.Model):
    __tablename__ = "documents"

    id          = db.Column(db.Integer, primary_key=True)
    user_id     = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    filename    = db.Column(db.String(255), nullable=False)
    original_name = db.Column(db.String(255), nullable=False)
    file_path   = db.Column(db.String(512), nullable=False)
    file_type   = db.Column(db.String(10))                # pdf | docx
    file_size   = db.Column(db.Integer)                   # bytes
    status      = db.Column(db.String(20), default="uploaded")
                  # uploaded | processing | ready | failed
    risk_level  = db.Column(db.String(10))                # low | medium | high
    risk_score  = db.Column(db.Float)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    processed_at = db.Column(db.DateTime)

    owner   = db.relationship("User",   back_populates="documents")
    clauses = db.relationship("Clause", back_populates="document",
                               cascade="all, delete-orphan", lazy=True)

    def __repr__(self):
        return f"<Document {self.original_name} [{self.status}]>"
