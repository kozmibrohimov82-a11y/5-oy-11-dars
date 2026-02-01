from fastapi.params import Depends,Form
from fastapi import FastAPI, UploadFile
import uvicorn
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.staticfiles import StaticFiles
from database import *
from schemas import *
import crud

app=FastAPI()
app.mount(f"/{MEDIA_DIR}",StaticFiles(directory="media"),name="media")

async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def startup_event():
    await init_db()

@app.post("/companys/",response_model=CompanyResponse,tags=["Company"])
async def create_company_endpoint(company:CompanyCreate,db:AsyncSession=Depends(get_db)):
    return await crud.create_company(company,db)

@app.get("/companys/",response_model=list[CompanyResponse],tags=["Company"])
async def read_companys_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_companys(db)
@app.get("/companys/{company_id}/",response_model=CompanyResponse,tags=["Company"])
async def read_company_endpoint(company_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.read_company(company_id,db)
@app.put("/companys/{company_id}/",response_model=CompanyResponse,tags=["Company"])
async def update_company_endpoint(company_id:int,company:CompanyCreate,db:AsyncSession=Depends(get_db)):
    return await crud.update_company(company_id,company,db)
@app.delete("/companys/{company_id}/",response_model=dict,tags=["Company"])
async def read_company_endpoint(company_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.delete_company(company_id,db)


@app.post("/buildings/",response_model=BuildingResponse,tags=["Building"])
async def create_building_endpoint(
    name: str=Form(...),
    adress: str=Form(...),
    image: UploadFile=None,
    sertificate:UploadFile=None,
    company_id:int=Form(...),
    db:AsyncSession=Depends(get_db)):
    building = BuildingCreate(name=name,adress=adress,company_id=company_id)
    return await crud.create_building(building, db, image, sertificate)

@app.get("/buildings/",response_model=list[BuildingResponse],tags=["Building"])
async def read_buildings_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_buildings(db)
@app.get("/buildings/{building_id}/",response_model=BuildingResponse,tags=["Building"])
async def read_building_endpoint(building_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.read_building(building_id,db)
@app.put("/buildings/{building_id}/",response_model=BuildingResponse,tags=["Building"])
async def read_building_endpoint(building_id:int,building:BuildingCreate,db:AsyncSession=Depends(get_db)):
    return await crud.update_building(building_id,building,db)
@app.delete("/buildings/{building_id}/",response_model=dict,tags=["Building"])
async def read_building_endpoint(building_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.delete_building(building_id,db)




















if __name__ == '__main__':
    uvicorn.run(app)
















