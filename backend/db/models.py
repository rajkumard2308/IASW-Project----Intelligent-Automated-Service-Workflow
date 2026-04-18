from sqlalchemy import Column, Integer, String, Float, DateTime, UniqueConstraint
from datetime import datetime
from backend.db.database import Base


class Request(Base):
    __tablename__ = "requests"

    __table_args__ = (
        UniqueConstraint(
            "customer_id",
            "old_name",
            "new_name",
            name="unique_request_constraint"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(String)
    change_type = Column(String)

    old_name = Column(String)
    new_name = Column(String)

    extracted_old_name = Column(String)
    extracted_new_name = Column(String)

    confidence_old_name = Column(Float)
    confidence_new_name = Column(Float)
    document_authenticity = Column(Float)
    forgery_flag = Column(String)

    overall_confidence = Column(Float)

    status = Column(String)

    filenet_reference = Column(String)

    checker_decision = Column(String, nullable=True)  # APPROVED / REJECTED
    checker_comments = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)