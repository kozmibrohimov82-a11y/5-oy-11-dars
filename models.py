from typing import Optional
from sqlalchemy import ForeignKey,String
from sqlalchemy.orm import Mapped,mapped_column,relationship

from database import Base

class Company(Base):
    __tablename__ = "company"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(150))
    info: Mapped[str] = mapped_column(String(150))
    adress: Mapped[str] = mapped_column(String(150))
    phone: Mapped[str] = mapped_column(String(14))

class Building(Base):
    __tablename__ = "building"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150))
    adress: Mapped[str] = mapped_column(String(150))
    image: Mapped[Optional[str]] = mapped_column(nullable=True)
    sertificate: Mapped[Optional[str]] = mapped_column(nullable=True)
    company_id:Mapped[int]=mapped_column(ForeignKey("company.id"))


