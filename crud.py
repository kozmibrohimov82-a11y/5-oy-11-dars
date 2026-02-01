from sqlalchemy.ext.asyncio import AsyncSession
import shutil
from pathlib import Path

from schemas import *
from models import *

from fastapi import HTTPException,UploadFile
from sqlalchemy import select
from database import MEDIA_DIR

async def create_company(company:CompanyCreate,db:AsyncSession) -> CompanyResponse:
    db_company=Company(**company.model_dump())
    db.add(db_company)
    await db.commit()
    await db.refresh(db_company)
    return CompanyResponse.model_validate(db_company)

async def read_companys(db:AsyncSession) -> list[CompanyResponse]:
    data=await db.execute(select(Company))
    companys=data.scalars().all()
    return [CompanyResponse.model_validate(company) for company in companys]

async def read_company(company_id:int,db:AsyncSession) -> CompanyResponse:
    db_company=await db.get(Company,company_id)
    if db_company is None:
        raise HTTPException(status_code=404,detail="Not found company")
    return CompanyResponse.model_validate(db_company)
async def update_company(company_id:int,company:CompanyCreate,db:AsyncSession) -> CompanyResponse:
    db_company =await db.get(Company, company_id)
    if db_company is None:
        raise HTTPException(status_code=404, detail="Not found company")
    for key,value in company:
        setattr(db_company,key,value)

    await db.commit()
    await db.refresh(db_company)
    return CompanyResponse.model_validate(db_company)

async def delete_company(company_id:int,db:AsyncSession) -> dict:
    db_company =await db.get(Company, company_id)
    if db_company is None:
        raise HTTPException(status_code=404, detail="Not found company")
    await db.delete(db_company)
    await db.commit()
    return {"message":"Delete company seccesful"}



async def create_building(building:BuildingCreate,db:AsyncSession,image:UploadFile=None,sertificate:UploadFile=None) -> BuildingResponse:
    if image:
        image_extension=image.filename.lower().split(".")[-1]
        if image_extension not in ["jpg","png"]:
            raise HTTPException(status_code=400,detail="Faqat jpg yoki png fayldagi rasmlarga ruxsat bor")
    if sertificate:
        sertificate_extension=sertificate.filename.lower().split(".")[-1]
        if sertificate_extension not in ["pdf"]:
            raise HTTPException(status_code=400,detail="Faqat pdf formatdagi videolarga ruxsat bor")
    db_building=Building(**building.model_dump())
    db.add(db_building)
    await db.commit()
    await db.refresh(db_building)
    if image:
        image_path=Path(MEDIA_DIR)/f"patient_{db_building.id}_image.{image_extension}"
        with image_path.open("wb") as buffer:
            shutil.copyfileobj(image.file,buffer)
        db_building.image=str(image_path)
    if sertificate:
        sertificate_path=Path(MEDIA_DIR)/f"patient_{db_building.id}_video.{sertificate_extension}"
        with sertificate_path.open("wb") as buffer:
            shutil.copyfileobj(sertificate.file,buffer)
        db_building.sertificate=str(sertificate_path)
    await db.commit()
    await db.refresh(db_building)
    return BuildingResponse.model_validate(db_building)

async def read_buildings(db:AsyncSession) -> list[BuildingResponse]:
    data=await db.execute(select(Building))
    buildings=data.scalars().all()
    return [BuildingResponse.model_validate(building) for building in buildings]

async def read_building(building_id:int,db:AsyncSession) -> BuildingResponse:
    db_building=await db.get(Building,building_id)
    if db_building is None:
        raise HTTPException(status_code=404,detail="Not found building")
    return BuildingResponse.model_validate(db_building)
async def update_building(building_id:int,building:BuildingCreate,db:AsyncSession) -> BuildingResponse:
    db_building =await db.get(Building, building_id)
    if db_building is None:
        raise HTTPException(status_code=404, detail="Not found building")
    for key,value in building:
        setattr(db_building,key,value)

    await db.commit()
    await db.refresh(db_building)
    return BuildingResponse.model_validate(db_building)

async def delete_building(building_id:int,db:AsyncSession) -> dict:
    db_building =await db.get(Building, building_id)
    if db_building is None:
        raise HTTPException(status_code=404, detail="Not found building")
    await db.delete(db_building)
    await db.commit()
    return {"message":"Delete building seccesful"}




