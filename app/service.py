from typing import Optional
from sqlalchemy.orm import Session
from models import Clinics, Doctors, Licenses
from schemas import ClinicCreate, DoctorCreate, DoctorUpdate

def create_clinic(db: Session, clinic_data: ClinicCreate):
    try:
        clinic = Clinics(**clinic_data.model_dump())
        db.add(clinic)
        db.commit()
        db.refresh(clinic)
        return clinic
    except Exception:
        db.rollback()
        raise

def get_clinic_by_id(db: Session, clinic_id: int):
    return db.query(Clinics).filter(Clinics.id == clinic_id).first()

def create_doctor(db: Session, doctor_data: DoctorCreate):
    clinic = db.query(Clinics).filter(Clinics.id == doctor_data.clinic_id).first()
    if clinic is None:
        return None

    try:
        doctor = Doctors(**doctor_data.model_dump())
        db.add(doctor)
        db.commit()
        db.refresh(doctor)
        return doctor
    except Exception:
        db.rollback()
        raise

def get_doctor_by_id(db: Session, doctor_id: int):
    return db.query(Doctors).filter(Doctors.id == doctor_id).first()

def update_doctor(db: Session, doctor_id: int, doctor_update: DoctorUpdate):
    doctor = get_doctor_by_id(db, doctor_id)
    if doctor is None:
        return None

    data = doctor_update.model_dump(exclude_unset=True)

    try:
        for key, value in data.items():
            setattr(doctor, key, value)

        db.commit()
        db.refresh(doctor)
        return doctor
    except Exception:
        db.rollback()
        raise

def delete_license(db: Session, license_id: int):
    license_obj = db.query(Licenses).filter(Licenses.id == license_id).first()

    if license_obj is None:
        return False

    try:
        db.delete(license_obj)
        db.commit()
        return True
    except Exception:
        db.rollback()
        raise

def get_doctors_by_clinic(db: Session, clinic_id: int):
    return db.query(Doctors).filter(Doctors.clinic_id == clinic_id).all()
