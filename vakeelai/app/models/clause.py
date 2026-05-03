from app import db
from datetime import datetime


class Clause(db.Model):
    __tablename__ = "clauses"

    id           = db.Column(db.Integer, primary_key=True)
    document_id  = db.Column(db.Integer, db.ForeignKey("documents.id"), nullable=False)
    clause_index = db.Column(db.Integer)              # order within document
    title        = db.Column(db.String(255))
    text         = db.Column(db.Text,     nullable=False)
    label        = db.Column(db.String(100))          # classified category
    confidence   = db.Column(db.Float)                # classifier confidence
    page_number  = db.Column(db.Integer)
    chroma_id    = db.Column(db.String(100))          # ChromaDB document ID
    created_at   = db.Column(db.DateTime, default=datetime.utcnow)

    document = db.relationship("Document", back_populates="clauses")

    def to_dict(self):
        return {
            "id":           self.id,
            "clause_index": self.clause_index,
            "title":        self.title,
            "text":         self.text,
            "label":        self.label,
            "confidence":   self.confidence,
            "page_number":  self.page_number,
        }

    def __repr__(self):
        return f"<Clause {self.clause_index}: {self.label}>"
