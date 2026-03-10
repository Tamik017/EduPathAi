from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List, Optional
from ..models.material import Material, Tag, UserMaterialView  # ← UserMaterialView из material.py
from ..models.user import User
from ..schemas.material import MaterialWithScore

class RecommendationService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_recommendations(self, user_id: int, limit: int = 20) -> List[MaterialWithScore]:
        """Получение персонализированных рекомендаций на основе интересов пользователя"""
        
        # Получаем пользователя с его интересами
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            return []
        
        user_interest_ids = [interest.id for interest in user.interests]
        
        if not user_interest_ids:
            # Если у пользователя нет интересов, возвращаем популярные материалы
            return self.get_popular_materials(limit)
        
        # Получаем все материалы с их тегами и считаем релевантность
        materials = self.db.query(Material).all()
        
        recommendations = []
        for material in materials:
            # Считаем количество совпадающих тегов
            material_tag_ids = [tag.id for tag in material.tags]
            common_tags = set(user_interest_ids) & set(material_tag_ids)
            relevance_score = len(common_tags)
            
            # Создаем объект с оценкой релевантности
            material_with_score = MaterialWithScore(
                id=material.id,
                title=material.title,
                description=material.description,
                content_type=material.content_type,
                difficulty_level=material.difficulty_level,
                duration_minutes=material.duration_minutes,
                author=material.author,
                url=material.url,
                created_at=material.created_at,
                tags=material.tags,
                relevance_score=relevance_score
            )
            
            if relevance_score > 0:
                recommendations.append(material_with_score)
        
        # Сортируем по убыванию релевантности
        recommendations.sort(key=lambda x: x.relevance_score, reverse=True)
        
        # Если недостаточно рекомендаций, добавляем популярные материалы
        if len(recommendations) < limit:
            popular = self.get_popular_materials(limit - len(recommendations))
            # Добавляем только те, которых еще нет в рекомендациях
            existing_ids = [r.id for r in recommendations]
            for material in popular:
                if material.id not in existing_ids:
                    # Преобразуем Material в MaterialWithScore
                    material_with_score = MaterialWithScore(
                        id=material.id,
                        title=material.title,
                        description=material.description,
                        content_type=material.content_type,
                        difficulty_level=material.difficulty_level,
                        duration_minutes=material.duration_minutes,
                        author=material.author,
                        url=material.url,
                        created_at=material.created_at,
                        tags=material.tags,
                        relevance_score=0
                    )
                    recommendations.append(material_with_score)
        
        return recommendations[:limit]
    
    def get_similar_materials(self, material_id: int, limit: int = 5) -> List[Material]:
        """Поиск похожих материалов по тегам"""
        material = self.db.query(Material).filter(Material.id == material_id).first()
        if not material:
            return []
        
        material_tag_ids = [tag.id for tag in material.tags]
        
        similar = self.db.query(Material)\
            .filter(Material.id != material_id)\
            .join(Material.tags)\
            .filter(Tag.id.in_(material_tag_ids))\
            .group_by(Material.id)\
            .order_by(func.count(Tag.id).desc())\
            .limit(limit)\
            .all()
        
        return similar
    
    def get_popular_materials(self, limit: int = 10) -> List[Material]:
        """Получение популярных материалов (по просмотрам)"""
        # UserMaterialView уже импортирован в начале файла
        popular = self.db.query(Material)\
            .outerjoin(UserMaterialView)\
            .group_by(Material.id)\
            .order_by(func.count(UserMaterialView.id).desc())\
            .limit(limit)\
            .all()
        
        return popular
    
    def update_user_interests_from_views(self, user_id: int):
        """Обновление интересов пользователя на основе просмотренных материалов"""
        from ..models.user import user_interests
        
        # Получаем теги из просмотренных материалов
        viewed_tags = self.db.query(Tag)\
            .join(Material.tags)\
            .join(UserMaterialView)\
            .filter(UserMaterialView.user_id == user_id)\
            .group_by(Tag.id)\
            .order_by(func.count(Tag.id).desc())\
            .limit(5)\
            .all()
        
        # Добавляем новые интересы
        for tag in viewed_tags:
            # Проверяем, есть ли уже такой интерес
            existing = self.db.execute(
                user_interests.select().where(
                    (user_interests.c.user_id == user_id) & 
                    (user_interests.c.tag_id == tag.id)
                )
            ).first()
            
            if not existing:
                self.db.execute(
                    user_interests.insert().values(user_id=user_id, tag_id=tag.id)
                )
        
        self.db.commit()