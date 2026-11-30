from sqlalchemy.orm import Session, joinedload

from app.models.database import Product, User
from app.models.shemas import ProductCreate


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    # Пример оптимизации N+1: жадно загружаем владельца
    def get_all_with_owners(self):
        # joinedload делает JOIN, чтобы получить продукты и их владельцев одним запросом
        return self.db.query(Product).options(joinedload(Product.owner)).all()

    def get_all(self):
        return self.db.query(Product).all()

    def get_by_id(self, product_id: int):
        return self.db.query(Product).filter(Product.id == product_id).first()

    def create(self, product_data: ProductCreate):
        db_product = Product(**product_data.model_dump())
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product

    def update(self, product_id: int, product_data: ProductCreate):
        db_product = self.get_by_id(product_id)
        if db_product:
            for key, value in product_data.model_dump().items():
                setattr(db_product, key, value)
            self.db.commit()
            self.db.refresh(db_product)
        return db_product

    def delete(self, product_id: int):
        db_product = self.get_by_id(product_id)
        if db_product:
            self.db.delete(db_product)
            self.db.commit()
            return True
        return False

    # Транзакция: перевод продукта другому пользователю
    def transfer_product(self, product_id: int, new_owner_id: int):
        try:
            product = (
                self.db.query(Product)
                .filter(Product.id == product_id)
                .with_for_update()
                .first()
            )
            if not product:
                raise ValueError('Продукт не найден')

            new_owner = (
                self.db.query(User).filter(User.id == new_owner_id).first()
            )
            if not new_owner:
                raise ValueError('Новый владелец не найден')

            product.owner_id = new_owner_id
            self.db.commit()  # Фиксируем изменения
            return product
        except Exception as e:
            self.db.rollback()  # Откатываем все изменения при ошибке
            raise e  # noqa: TRY201
