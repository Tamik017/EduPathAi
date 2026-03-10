from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from ..core.database import get_db
from ..models.material import Material, Tag, UserMaterialView  # 👈 Добавлен UserMaterialView
from ..models.user import User
from ..schemas.material import Material as MaterialSchema, MaterialWithScore
from ..api.auth import get_current_user
from ..services.recommendation import RecommendationService
from datetime import datetime

router = APIRouter(prefix="/materials", tags=["materials"])

@router.get("/", response_model=List[MaterialSchema])
def get_materials(
    skip: int = 0,
    limit: int = 50,
    content_type: Optional[str] = None,
    difficulty: Optional[str] = None,
    tag: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Получение списка материалов с фильтрацией"""
    query = db.query(Material)
    
    if content_type:
        query = query.filter(Material.content_type == content_type)
    
    if difficulty:
        query = query.filter(Material.difficulty_level == difficulty)
    
    if tag:
        query = query.join(Material.tags).filter(Tag.name == tag)
    
    if search:
        query = query.filter(
            or_(
                Material.title.ilike(f"%{search}%"),
                Material.description.ilike(f"%{search}%"),
                Material.author.ilike(f"%{search}%")
            )
        )
    
    materials = query.offset(skip).limit(limit).all()
    return materials

@router.get("/{material_id}", response_model=MaterialSchema)
def get_material(
    material_id: int,
    current_user: Optional[User] = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение конкретного материала"""
    material = db.query(Material).filter(Material.id == material_id).first()
    if not material:
        raise HTTPException(status_code=404, detail="Material not found")
    
    # Записываем просмотр, если пользователь авторизован
    if current_user:
        # Проверяем, не смотрел ли уже пользователь этот материал
        existing_view = db.query(UserMaterialView).filter(
            UserMaterialView.user_id == current_user.id,
            UserMaterialView.material_id == material_id
        ).first()
        
        if not existing_view:
            view = UserMaterialView(
                user_id=current_user.id,
                material_id=material_id,
                viewed_at=datetime.now()
            )
            db.add(view)
            db.commit()
    
    return material

@router.get("/recommendations/", response_model=List[MaterialWithScore])
def get_recommendations(
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение персонализированных рекомендаций"""
    service = RecommendationService(db)
    recommendations = service.get_recommendations(current_user.id, limit)
    return recommendations

@router.get("/{material_id}/similar", response_model=List[MaterialSchema])
def get_similar_materials(
    material_id: int,
    limit: int = 5,
    db: Session = Depends(get_db)
):
    """Получение похожих материалов"""
    service = RecommendationService(db)
    similar = service.get_similar_materials(material_id, limit)
    return similar

@router.post("/{material_id}/view")
def record_view(
    material_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Запись просмотра материала"""
    material = db.query(Material).filter(Material.id == material_id).first()
    if not material:
        raise HTTPException(status_code=404, detail="Material not found")
    
    # Проверяем, не смотрел ли уже пользователь этот материал
    existing_view = db.query(UserMaterialView).filter(
        UserMaterialView.user_id == current_user.id,
        UserMaterialView.material_id == material_id
    ).first()
    
    if not existing_view:
        view = UserMaterialView(
            user_id=current_user.id,
            material_id=material_id
        )
        db.add(view)
        db.commit()
    
    return {"message": "View recorded"}