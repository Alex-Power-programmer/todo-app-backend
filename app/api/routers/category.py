from fastapi import APIRouter, Depends, HTTPException
from starlette import status

from app.api.dependencies import get_category_service
from app.schemas.category import CategorySchema, CategoryCreateSchema
from app.services.category import CategoryService, CategoryNotFound

router = APIRouter(prefix='/categories')


@router.get('')
def read_(category_service: CategoryService = Depends(get_category_service)) -> list[CategorySchema]:
    return category_service.list_categories()


@router.post('', status_code=status.HTTP_201_CREATED)
def create_category(
        payload: CategoryCreateSchema,
        category_service: CategoryService = Depends(get_category_service)
) -> CategorySchema:
    return category_service.create_category(category_create=payload)


@router.patch('/{category_id}')
def update_category(
        category_id: str,
        payload: CategoryCreateSchema,
        category_service: CategoryService = Depends(get_category_service)
) -> CategorySchema:
    try:
        return category_service.update_category(category_update=payload, category_id=category_id)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@router.delete('/{category_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: str, category_service: CategoryService = Depends(get_category_service)) -> None:
    try:
        return category_service.delete_category(category_id=category_id)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
