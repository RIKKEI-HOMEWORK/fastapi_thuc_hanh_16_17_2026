from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, Relationship


from models.base import Base

class Clinics(Base):
    __tablename__ = "clinics"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    clinic_name: Mapped[str] = mapped_column(String(100), nullable=False)
    specialty: Mapped[str] = mapped_column(String(100), nullable=False)
    
    doctors = Relationship("Doctors", back_populates="clinics")