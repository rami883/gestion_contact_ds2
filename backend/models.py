from sqlalchemy import Column, Integer, String, Boolean
from pydantic import BaseModel
from database import Base
from typing import Optional

# Modèle SQLAlchemy (Base de données)
class Person(Base):
    __tablename__ = "persons"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, index=True)
    prenom = Column(String, index=True)
    telephone = Column(String, unique=True, index=True)
    is_favorite = Column(Boolean, default=False)
    avatar_color = Column(String, default="4CAF50")

# Modèles Pydantic (Validation API)
class PersonCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str
    # Ajoutez ces lignes pour accepter les valeurs envoyées par Flutter
    is_favorite: Optional[bool] = False
    avatar_color: Optional[str] = "4CAF50"

class PersonUpdate(BaseModel):
    nom: Optional[str] = None
    prenom: Optional[str] = None
    telephone: Optional[str] = None
    is_favorite: Optional[bool] = None
    avatar_color: Optional[str] = None

class PersonResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    is_favorite: bool = False
    avatar_color: str = "4CAF50"

    class Config:
        from_attributes = True
