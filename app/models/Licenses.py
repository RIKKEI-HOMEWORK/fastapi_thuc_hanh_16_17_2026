from sqlalchemy import Integer, String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, Relationship

from models.base import Base

class Licenses(Base):
    __tablename__ = "licenses"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    license_number: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    issue_by: Mapped[str] = mapped_column(String(100), nullable=False)
    docter_id: Mapped[int] = mapped_column(Integer, ForeignKey("doctors.id"), unique=True)
    
    doctors = Relationship("Doctors", back_populates="licenses")