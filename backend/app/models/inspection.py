from datetime import datetime

from app.extensions import db


class Inspection(db.Model):
    __tablename__ = "inspection"

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey("client.id"), nullable=False)

    result = db.Column(db.String(20), nullable=False)  # "intact" / "defective"
    inspected_at = db.Column(db.DateTime, default=datetime.utcnow)

    client = db.relationship("Client", backref="inspections")
    defects = db.relationship("Defect", back_populates="inspection", lazy="dynamic", cascade="all, delete-orphan")

    # product = db.relationship("Product", backref="inspections") # Это было закомментировано
