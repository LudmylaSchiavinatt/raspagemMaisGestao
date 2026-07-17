from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, JSON
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Dict, Any

# ==========================================
# 1. CONFIGURAÇÃO DO BANCO DE DADOS (SQLite)
# ==========================================
# Agora o banco tem um nome genérico
DATABASE_URL = "sqlite:///./catalogo_sakata.db" 
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ==========================================
# 2. MODELO DO BANCO DE DADOS (SQLAlchemy)
# ==========================================
class CultivarDB(Base):
    __tablename__ = "cultivares"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Novos campos de hierarquia
    grupo = Column(String, index=True)    # Ex: "Folhosas", "Frutas", "Solanáceas"
    cultura = Column(String, index=True)  # Ex: "Alface", "Melão", "Tomate"
    
    # Campos que você já raspava
    nome = Column(String, index=True)
    categoria = Column(String, index=True) # Ex: "americana-de-inverno", "cereja"
    pontos_fortes = Column(String)
    caracteristicas = Column(String)
    epoca_cultivo = Column(String)
    tipo_cultivo = Column(String)
    ciclo_dias = Column(Integer, nullable=True)
    resistencias = Column(JSON) 
    tolerancias = Column(JSON)  
    url = Column(String)

# Cria a tabela no banco de dados se não existir
Base.metadata.create_all(bind=engine)

# ==========================================
# 3. MODELOS DE VALIDAÇÃO (Pydantic)
# ==========================================
class CultivarCreate(BaseModel):
    grupo: str
    cultura: str
    nome: str
    categoria: str
    pontos_fortes: str
    caracteristicas: str
    epoca_cultivo: str
    tipo_cultivo: str
    ciclo_dias: Optional[int] = None
    resistencias: Dict[str, Any]
    tolerancias: List[str]
    url: str

class Cultivar(CultivarCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

# ==========================================
# 4. ROTAS DA API (FastAPI)
# ==========================================
app = FastAPI(
    title="API Catálogo Agrícola",
    description="API contendo dados raspados de hortaliças, frutos e raízes."
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Rota: Inserir Várias Sementes (Carga da sua raspagem)
@app.post("/cultivares/lote/", tags=["Cadastro Lote"])
def carga_em_lote(cultivares: List[CultivarCreate], db: Session = Depends(get_db)):
    db_items = [CultivarDB(**item.model_dump()) for item in cultivares]
    db.add_all(db_items)
    db.commit()
    return {"mensagem": f"{len(db_items)} produtos cadastrados com sucesso!"}

# Rota: Listar todo o catálogo
@app.get("/cultivares/", response_model=List[Cultivar], tags=["Leitura"])
def listar_todos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(CultivarDB).offset(skip).limit(limit).all()

# Rota: Buscar por Grupo Macro (Ex: "Solanáceas")
@app.get("/cultivares/grupo/{grupo}", response_model=List[Cultivar], tags=["Filtros"])
def buscar_por_grupo(grupo: str, db: Session = Depends(get_db)):
    return db.query(CultivarDB).filter(CultivarDB.grupo.ilike(f"%{grupo}%")).all()

# Rota: Buscar por Cultura Específica (Ex: "Tomate")
@app.get("/cultivares/cultura/{cultura}", response_model=List[Cultivar], tags=["Filtros"])
def buscar_por_cultura(cultura: str, db: Session = Depends(get_db)):
    return db.query(CultivarDB).filter(CultivarDB.cultura.ilike(f"%{cultura}%")).all()