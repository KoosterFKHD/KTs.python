from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator


class ProductCreate(BaseModel):
    name: str = Field(
        min_length=2, max_length=100,
        description="Название товара",
        examples=["Ноутбук", "Смартфон"]
    )
    price: float = Field(
        gt=0,
        description="Цена товара в рублях. Должна быть больше нуля",
        examples=[59999.99, 12999.50]
    )


class UserCreate(BaseModel):
    name: str = Field(
        min_length=2, max_length=50,
        description="Имя пользователя",
        examples=["Матвей"]
    )
    age: int = Field(
        gt=0, le=120,
        description="Возраст пользователя",
        examples=[20]
    )
    third_name: str | None = None
    email: str = Field(
        default="info@mail.ru",
        description="Электронная почта пользователя",
        examples=["user@example.com"]
    )

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("Email должен содержать символ @")
        return value


users = [
    {"id": 1, "name": "Матвей"},
    {"id": 2, "name": "Андрей"},
]

products = {
    1: {"name": "Ноутбук"},
    2: {"name": "Смартфон"},
}

app = FastAPI(
    title="API Каталога",
    description="Приложение для управления товарами и пользователями.",
    version="1.0.0",
)


@app.get(
    "/users/{user_id}", tags=["Пользователи"],
    summary="Получить пользователя по ID",
    description="Ищет пользователя по его ID. Если пользователя нет, возвращает ошибку 404.",
)
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="Нет такого id")


@app.post(
    "/users", tags=["Пользователи"],
    summary="Создать нового пользователя",
    description="Принимает данные пользователя, проверяет email и возвращает его.",
)
def create_user(new_user: UserCreate):
    return new_user


@app.get(
    "/products", tags=["Товары"],
    summary="Получить список всех товаров",
    description="Возвращает словарь со всеми товарами из базы.",
)
def get_all_products():
    return products


@app.get(
    "/products/{product_id}", tags=["Товары"],
    summary="Получить товар по ID",
    description="Ищет товар по его ID. Если товара нет, возвращает ошибку 404.",
)
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Нет такого id")
    return products[product_id]


@app.post(
    "/product", tags=["Товары"],
    summary="Добавить новый товар",
    description="Создает новый товар, автоматически присваивает ему ID и сохраняет.",
)
def create_product(new_product: ProductCreate):
    new_id = max(products.keys()) + 1 if products else 1
    products[new_id] = new_product.model_dump()
    return {"id": new_id, **new_product.model_dump()}
