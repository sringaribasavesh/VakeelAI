"""
seed_demo.py
════════════════════════════════════════════════════════════════
Seeds the database with demo data so you can test VakeelAI
without uploading a real PDF.

USAGE (run once after: python run.py started once):
    python seed_demo.py

Creates:
  - Admin user:   admin@vakeelai.com  / password: admin123
  - Regular user: user@vakeelai.com   / password: user123
  - One sample contract in the DB (text-based, no real file)
════════════════════════════════════════════════════════════════
"""
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("FLASK_ENV", "development")

from app import create_app, db, bcrypt
from app.models.user     import User
from app.models.document import Document
from app.models.clause   import Clause
from datetime import datetime

SAMPLE_CLAUSES = [
    {
        "index": 1, "title": "Confidentiality",
        "label": "Confidentiality / NDA", "confidence": 0.94, "page": 2,
        "text": "Each party agrees to keep all information received from the other party "
                "strictly confidential. The receiving party shall not disclose, publish, "
                "or disseminate Confidential Information to any third party without the "
                "prior written consent of the disclosing party. This obligation shall "
                "survive termination of this Agreement for a period of five (5) years.",
    },
    {
        "index": 2, "title": "Termination",
        "label": "Termination", "confidence": 0.91, "page": 4,
        "text": "Either party may terminate this Agreement by providing thirty (30) days "
                "written notice to the other party. Termination for cause is effective "
                "immediately upon written notice if the other party materially breaches "
                "this Agreement and fails to cure such breach within fifteen (15) days "
                "of receiving notice of the breach.",
    },
    {
        "index": 3, "title": "Governing Law",
        "label": "Governing Law", "confidence": 0.97, "page": 6,
        "text": "This Agreement shall be governed by and construed in accordance with "
                "the laws of the State of Karnataka, India, without regard to its "
                "conflict of law provisions. The parties consent to the exclusive "
                "jurisdiction of the courts located in Bengaluru, Karnataka.",
    },
    {
        "index": 4, "title": "Limitation of Liability",
        "label": "Limitation of Liability", "confidence": 0.89, "page": 5,
        "text": "In no event shall either party be liable to the other for any indirect, "
                "incidental, special, exemplary, or consequential damages. The total "
                "aggregate liability of either party shall not exceed the total fees "
                "paid or payable under this Agreement in the twelve (12) months "
                "preceding the claim.",
    },
    {
        "index": 5, "title": "Arbitration",
        "label": "Arbitration / Dispute Resolution", "confidence": 0.88, "page": 7,
        "text": "Any dispute or claim arising out of or in connection with this Agreement "
                "shall be finally settled by binding arbitration in Bengaluru under the "
                "rules of the Indian Council of Arbitration. The arbitration shall be "
                "conducted in English and the decision shall be final and binding.",
    },
    {
        "index": 6, "title": "Payment Terms",
        "label": "Payment / Compensation", "confidence": 0.93, "page": 3,
        "text": "The Client shall pay the Service Provider a monthly retainer of "
                "INR 1,50,000 (One Lakh Fifty Thousand Rupees) payable within fifteen "
                "(15) days of the invoice date. All payments are non-refundable. "
                "Late payments shall attract interest at 1.5% per month.",
    },
    {
        "index": 7, "title": "Intellectual Property",
        "label": "Intellectual Property", "confidence": 0.90, "page": 4,
        "text": "All work product, deliverables, inventions, and intellectual property "
                "created by the Service Provider in the course of performing services "
                "under this Agreement shall be the exclusive property of the Client "
                "upon full payment. The Service Provider hereby assigns all rights, "
                "title, and interest to the Client.",
    },
    {
        "index": 8, "title": "Force Majeure",
        "label": "Force Majeure", "confidence": 0.85, "page": 8,
        "text": "Neither party shall be held liable for any failure or delay in "
                "performance due to circumstances beyond its reasonable control, "
                "including acts of God, natural disasters, pandemics, government "
                "regulations, war, civil unrest, or power failures.",
    },
]


def seed():
    app = create_app()
    with app.app_context():
        # ── Create users ─────────────────────────────────────────────────────
        if not User.query.filter_by(email="admin@vakeelai.com").first():
            admin = User(username="admin", email="admin@vakeelai.com", role="admin")
            admin.set_password("admin123")
            db.session.add(admin)
            print("  ✅ Admin user created: admin@vakeelai.com / admin123")
        else:
            print("  ⚠️  Admin already exists.")

        if not User.query.filter_by(email="user@vakeelai.com").first():
            user = User(username="demouser", email="user@vakeelai.com", role="user")
            user.set_password("user123")
            db.session.add(user)
            print("  ✅ Demo user created: user@vakeelai.com / user123")
        else:
            print("  ⚠️  Demo user already exists.")

        db.session.commit()

        # ── Create sample document ────────────────────────────────────────────
        admin = User.query.filter_by(email="admin@vakeelai.com").first()

        # Create a fake text file as "contract"
        fake_path = os.path.join(app.config["UPLOAD_FOLDER"], "sample_nda.txt")
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        with open(fake_path, "w") as f:
            f.write("SAMPLE NON-DISCLOSURE AGREEMENT\n\n")
            for c in SAMPLE_CLAUSES:
                f.write(f"{c['index']}. {c['title']}\n{c['text']}\n\n")

        if not Document.query.filter_by(original_name="Sample_NDA_Agreement.pdf").first():
            doc = Document(
                user_id       = admin.id,
                filename      = "sample_nda.txt",
                original_name = "Sample_NDA_Agreement.pdf",
                file_path     = fake_path,
                file_type     = "pdf",
                file_size     = 8240,
                status        = "ready",
                risk_level    = "Medium",
                risk_score    = 42.5,
                processed_at  = datetime.utcnow(),
            )
            db.session.add(doc)
            db.session.flush()

            # Add clauses
            for raw in SAMPLE_CLAUSES:
                clause = Clause(
                    document_id  = doc.id,
                    clause_index = raw["index"],
                    title        = raw["title"],
                    text         = raw["text"],
                    label        = raw["label"],
                    confidence   = raw["confidence"],
                    page_number  = raw["page"],
                    chroma_id    = f"demo_clause_{raw['index']}",
                )
                db.session.add(clause)

            db.session.commit()
            print(f"  ✅ Sample document created with {len(SAMPLE_CLAUSES)} clauses")
        else:
            print("  ⚠️  Sample document already exists.")

        print("\n" + "═" * 50)
        print("  Demo data seeded successfully!")
        print("  Open: http://localhost:5000/auth/login")
        print("  Admin:  admin@vakeelai.com  / admin123")
        print("  User:   user@vakeelai.com   / user123")
        print("═" * 50)


if __name__ == "__main__":
    seed()
