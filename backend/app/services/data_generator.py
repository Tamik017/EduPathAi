from faker import Faker
import random
from sqlalchemy.orm import Session
from ..models.material import Material, Tag

fake = Faker('ru_RU')

class DataGenerator:
    def __init__(self):
        self.tags_data = [
            ('Python', 'programming'),
            ('JavaScript', 'programming'),
            ('Java', 'programming'),
            ('C++', 'programming'),
            ('SQL', 'programming'),
            ('HTML/CSS', 'programming'),
            ('React', 'programming'),
            ('Django', 'programming'),
            ('Flask', 'programming'),
            ('Git', 'programming'),
            ('Machine Learning', 'data_science'),
            ('Data Analysis', 'data_science'),
            ('Deep Learning', 'data_science'),
            ('Statistics', 'data_science'),
            ('Pandas', 'data_science'),
            ('NumPy', 'data_science'),
            ('TensorFlow', 'data_science'),
            ('R', 'data_science'),
            ('UI/UX', 'design'),
            ('Graphic Design', 'design'),
            ('Figma', 'design'),
            ('Photoshop', 'design'),
            ('Illustrator', 'design'),
            ('3D Modeling', 'design'),
            ('Animation', 'design'),
            ('Color Theory', 'design'),
            ('Marketing', 'business'),
            ('Management', 'business'),
            ('Finance', 'business'),
            ('Startup', 'business'),
            ('Leadership', 'business'),
            ('Project Management', 'business'),
            ('Sales', 'business'),
            ('CRM', 'business'),
            ('English', 'languages'),
            ('Spanish', 'languages'),
            ('French', 'languages'),
            ('German', 'languages'),
            ('Chinese', 'languages'),
            ('Japanese', 'languages'),
            ('Russian', 'languages'),
            ('Algebra', 'mathematics'),
            ('Calculus', 'mathematics'),
            ('Geometry', 'mathematics'),
            ('Discrete Math', 'mathematics'),
            ('Linear Algebra', 'mathematics'),
            ('Mechanics', 'physics'),
            ('Thermodynamics', 'physics'),
            ('Quantum Physics', 'physics'),
            ('Astronomy', 'physics'),
            ('Electrodynamics', 'physics'),
            ('History', 'humanities'),
            ('Philosophy', 'humanities'),
            ('Psychology', 'humanities'),
            ('Sociology', 'humanities'),
            ('Literature', 'humanities'),
            ('Art History', 'humanities'),
        ]
        
        self.content_types = ['course', 'article', 'video']
        self.difficulty_levels = ['beginner', 'intermediate', 'advanced']
    
    def reset_sequences(self, db: Session):
        """Сброс всех последовательностей ID в базе данных"""
        from sqlalchemy import text
        
        sequences = [
            'tags_id_seq',
            'materials_id_seq',
            'users_id_seq',
            'user_material_views_id_seq'
        ]
        
        for seq in sequences:
            try:
                db.execute(text(f"ALTER SEQUENCE {seq} RESTART WITH 1;"))
            except Exception:
                pass
        
        db.commit()
    
    def generate_all(self, db: Session):
        """Генерация данных"""
        from sqlalchemy import text
        
        # Очищаем таблицы
        db.execute(text("TRUNCATE TABLE material_tags CASCADE;"))
        db.execute(text("TRUNCATE TABLE user_interests CASCADE;"))
        db.execute(text("TRUNCATE TABLE user_material_views CASCADE;"))
        db.execute(text("TRUNCATE TABLE materials CASCADE;"))
        db.execute(text("TRUNCATE TABLE tags CASCADE;"))
        db.execute(text("TRUNCATE TABLE users CASCADE;"))
        db.commit()
        
        # Сбрасываем последовательности
        self.reset_sequences(db)
        
        # Вставка тегов
        for name, category in self.tags_data:
            tag = Tag(name=name, category=category)
            db.add(tag)
            db.flush()
        
        db.commit()
        
        # Получаем все теги для связей
        tags = db.query(Tag).all()
        tag_ids = [tag.id for tag in tags]
        
        # Вставка материалов
        for i in range(50):
            content_type = random.choice(self.content_types)
            difficulty = random.choice(self.difficulty_levels)
            
            if content_type == 'course':
                title = f"Курс: {fake.job()} - {fake.word().capitalize()}"
            elif content_type == 'article':
                title = f"Статья: {fake.sentence(nb_words=6)}"
            else:
                title = f"Видео: {fake.catch_phrase()}"
            
            material = Material(
                title=title,
                description=fake.paragraph(nb_sentences=3),
                content_type=content_type,
                difficulty_level=difficulty,
                duration_minutes=random.randint(10, 600),
                author=fake.name(),
                url=fake.url()
            )
            
            db.add(material)
            db.flush()
            
            # Добавляем случайные теги
            num_tags = random.randint(1, min(3, len(tag_ids)))
            selected_tags = random.sample(tag_ids, num_tags)
            for tag_id in selected_tags:
                tag = db.query(Tag).filter(Tag.id == tag_id).first()
                if tag:
                    material.tags.append(tag)
        
        db.commit()
        
        # Возвращаем только количество созданных объектов
        return {
            "tags": len(self.tags_data),
            "materials": 50
        }