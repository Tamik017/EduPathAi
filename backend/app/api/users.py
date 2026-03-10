from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..models.user import User
from ..models.material import Tag, UserMaterialView
from ..schemas.user import User as UserSchema
from ..schemas.material import Tag as TagSchema, Material as MaterialSchema
from ..api.auth import get_current_user

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me/interests", response_model=List[TagSchema])
def get_my_interests(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение интересов текущего пользователя"""
    return current_user.interests

@router.post("/me/interests", response_model=UserSchema)
def update_interests(
    tag_ids: List[int],
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Обновление интересов пользователя (можно передать пустой список)"""
    # Разрешаем пустой список (удаление всех интересов)
    
    # Очищаем текущие интересы
    current_user.interests = []
    
    # Если есть новые интересы - добавляем их
    if tag_ids:
        tags = db.query(Tag).filter(Tag.id.in_(tag_ids)).all()
        
        # Проверяем, что все запрошенные теги существуют
        if len(tags) != len(tag_ids):
            raise HTTPException(status_code=400, detail="Некоторые теги не найдены")
        
        current_user.interests.extend(tags)
    
    db.commit()
    db.refresh(current_user)
    
    return current_user

@router.get("/me/viewed-materials", response_model=List[MaterialSchema])
def get_viewed_materials(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение просмотренных материалов"""
    viewed = db.query(UserMaterialView)\
        .filter(UserMaterialView.user_id == current_user.id)\
        .order_by(UserMaterialView.viewed_at.desc())\
        .all()
    
    materials = [view.material for view in viewed]
    return materials

@router.get("/available-tags", response_model=List[TagSchema])
def get_available_tags(db: Session = Depends(get_db)):
    """Получение всех доступных тегов"""
    return db.query(Tag).all()