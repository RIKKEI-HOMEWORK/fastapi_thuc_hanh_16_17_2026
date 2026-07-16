from sqlalchemy import Integer, String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, Relationship

from models.base import Base

class Doctors(Base):
    __tablename__ = "doctors"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    doctor_code: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    salary: Mapped[float] = mapped_column(Float, nullable=False)
    clinic_id: Mapped[int] = mapped_column(Integer, ForeignKey("students.id"), unique=True)
    
    clinics = Relationship("Clinics", back_populates="doctors", uselist=False)