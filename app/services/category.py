from sqlalchemy.orm import Session

from app.repositories.category import CategoryRepository
from app.schemas.category import CategorySchema, CategoryCreateSchema


class CategoryNotFound(Exception):
    """Катерия не найдена в БД"""


class CategoryService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.category_repository = CategoryRepository(db=db)

    def list_categories(self) -> list[CategorySchema]:
        category_orm = self.category_repository.get_all()
        return [CategorySchema.model_validate(category) for category in category_orm]

    def create_category(self, category_create: CategoryCreateSchema) -> CategorySchema:
        new_category = self.category_repository.create(name=category_create.name)
        self.db.commit()
        return CategorySchema.model_validate(new_category)

    def update_category(self, category_id: str, category_update: CategoryCreateSchema) -> CategorySchema:
        category_for_update = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_update:
            raise CategoryNotFound(f'Задача с d {category_id} не найдена')

        if category_update.name is not None:
            category_for_update.name = category_update.name

        self.db.commit()
        return CategorySchema.model_validate(category_for_update)

    def delete_category(self, category_id: str) -> None:
        category_for_delete = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_delete:
            raise CategoryNotFound(f'Задача с d {category_id} не найдена')

        self.db.delete(category_for_delete)
        self.db.commit()
