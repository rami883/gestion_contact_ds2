from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import uvicorn

# Importer la DB et les modèles
from database import SessionLocal, engine
import models
from models import Person, PersonResponse, PersonUpdate, PersonCreate

# Créer toutes les tables si elles n'existent pas
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Contact Manager API")

# ================= CONFIGURATION CORS (IMPORTANT POUR FLUTTER WEB) =================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permet toutes les origines pour dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ================================================================================

# Dépendance pour obtenir la session de DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ===================== ROUTES =====================

# Récupérer tous les contacts
@app.get("/personnes", response_model=List[PersonResponse])
def get_persons(db: Session = Depends(get_db)):
    return db.query(Person).all()

# Ajouter un contact
@app.post("/personnes", response_model=PersonResponse)
def create_person(person: PersonCreate, db: Session = Depends(get_db)):
    # Vérifier si le téléphone existe déjà
    db_person = db.query(Person).filter(Person.telephone == person.telephone).first()
    if db_person:
        raise HTTPException(status_code=400, detail="Ce numéro de téléphone est déjà enregistré")
    
    new_person = Person(
        nom=person.nom,
        prenom=person.prenom,
        telephone=person.telephone,
        is_favorite=getattr(person, 'is_favorite', False),
        avatar_color=getattr(person, 'avatar_color', '4CAF50')
    )
    db.add(new_person)
    db.commit()
    db.refresh(new_person)
    return new_person

# Supprimer un contact
@app.delete("/personnes/{person_id}")
def delete_person(person_id: int, db: Session = Depends(get_db)):
    person = db.query(Person).filter(Person.id == person_id).first()
    if not person:
        raise HTTPException(status_code=404, detail="Personne non trouvée")
    db.delete(person)
    db.commit()
    return {"message": "Personne supprimée avec succès"}

# Mettre à jour un contact
@app.put("/personnes/{person_id}", response_model=PersonResponse)
def update_person(person_id: int, person_update: PersonUpdate, db: Session = Depends(get_db)):
    db_person = db.query(Person).filter(Person.id == person_id).first()
    if not db_person:
        raise HTTPException(status_code=404, detail="Personne non trouvée")

    update_data = person_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_person, key, value)

    db.commit()
    db.refresh(db_person)
    return db_person

# ===================== LANCEMENT DU SERVEUR =====================
if __name__ == "__main__":
    # On écoute sur 0.0.0.0 pour que Flutter Web et Android puissent accéder
    uvicorn.run(app, host="0.0.0.0", port=8001)
