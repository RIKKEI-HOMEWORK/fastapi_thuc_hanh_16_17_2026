from fastapi import FastAPI, APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

import service
from database import engine, get_db
from models import Base, Clinics
from schemas import *

from routers.health import health

from math import ceil


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(health)

@app.exception_handler(IntegrityError)
async def integrity_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc.orig)}
    )

@app.post("/clinics", response_model=ClinicResponse, status_code=201)
def create_clinic(clinic_data: ClinicCreate, db: Session = Depends(get_db)):
    return service.create_clinic(db, clinic_data)

@app.get("/clinics", response_model=ClinicResponse)
def get_clinics(page: int = 1, limit: int = 10, search: str | None = None, db: Session = Depends(get_db)):
    query = db.query(Clinics)

    if search:
        query = query.filter(Clinics.clinic_name.ilike(f"%{search}%"))

    total = query.count()
    clinics = query.offset((page - 1) * limit).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "total_pages": ceil(total / limit) if total else 0,
        "data": clinics
    }

@app.get("/clinics/{clinic_id}", response_model=ClinicDetailResponse)
def get_clinic(clinic_id: int, db: Session = Depends(get_db)):
    clinic = service.get_clinic_by_id(db, clinic_id)

    if clinic is None:
        raise HTTPException(status_code=404, detail="Clinic not found")

    return clinic

@app.post("/doctors", response_model=DoctorResponse, status_code=201)
def create_doctor(doctor_data: DoctorCreate, db: Session = Depends(get_db)):
    try:
        doctor = service.create_doctor(db, doctor_data)

        if doctor is None:
            raise HTTPException(status_code=400, detail="Clinic not found")

        return doctor

    except IntegrityError:
        raise HTTPException(status_code=409, detail="Doctor code already exists")

@app.get("/doctors/{doctor_id}", response_model=DoctorResponse)
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = service.get_doctor_by_id(db, doctor_id)

    if doctor is None:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return doctor

@app.patch("/doctors/{doctor_id}", response_model=DoctorResponse)
def update_doctor(doctor_id: int, doctor_update: DoctorUpdate, db: Session = Depends(get_db)):
    doctor = service.update_doctor(db, doctor_id, doctor_update)

    if doctor is None:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return doctor

@app.get("/doctors", response_model=list[DoctorResponse])
def get_doctors(clinic_id: int, db: Session = Depends(get_db)):
    return service.get_doctors_by_clinic(db, clinic_id)

@app.delete("/licenses/{license_id}")
def delete_license(license_id: int, db: Session = Depends(get_db)):
    deleted = service.delete_license(db, license_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="License not found")

    return {"message": "Deleted"}
