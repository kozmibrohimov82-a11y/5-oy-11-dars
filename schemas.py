from pydantic import BaseModel
from typing import Optional

class CompanyCreate(BaseModel):
    name:str
    info:str
    adress:str
    phone:str

class CompanyResponse(CompanyCreate):
    id:int

    class Config:
        from_attributes=True

class BuildingCreate(BaseModel):
    name: str
    adress: str
    image: Optional[str]=None
    sertificate: Optional[str]=None
    company_id: int
class BuildingResponse(BuildingCreate):
    id:int

    class Config:
        from_attributes=True
