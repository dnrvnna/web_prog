from app.models.shemas import ProductCreate
from app.repos.product_repo import ProductRepository


class ProductService:
    def __init__(self, repo: ProductRepository):
        self.repo = repo

    # --- Методы для Лабы 7 (N+1 и транзакции) ---
    def get_products_with_owners(self):
        return self.repo.get_all_with_owners()

    def transfer(self, product_id: int, new_owner_id: int):
        return self.repo.transfer_product(product_id, new_owner_id)

    # --- Старые CRUD-методы (которые мы потеряли) ---
    def get_all_products(self):
        return self.repo.get_all()

    def get_product_by_id(self, product_id: int):
        return self.repo.get_by_id(product_id)

    def create_product(self, product_data: ProductCreate):
        # Здесь могут быть бизнес-правила перед созданием
        return self.repo.create(product_data)

    def update_product(self, product_id: int, product_data: ProductCreate):
        return self.repo.update(product_id, product_data)

    def delete_product(self, product_id: int):
        return self.repo.delete(product_id)
