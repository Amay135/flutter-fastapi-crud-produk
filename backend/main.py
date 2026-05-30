from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pymysql

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Product(BaseModel):
    id: int | None = None
    title: str
    description: str
    price: float
    rating: float
    thumbnail: str

class Products:
    @staticmethod
    def get_db():
        return pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="product_api",
            cursorclass=pymysql.cursors.DictCursor,
        )

    @classmethod
    def all(cls):
        db = cls.get_db()
        try:
            with db.cursor() as cursor:
                cursor.execute("SELECT * FROM products")
                items = cursor.fetchall()
                return [Product(**item) for item in items]
        finally:
            db.close()

    @classmethod
    def get(cls, id: int):
        db = cls.get_db()
        try:
            with db.cursor() as cursor:
                cursor.execute("SELECT * FROM products WHERE id = %s", (id,))
                item = cursor.fetchone()
                if item:
                    return Product(**item)
                return None
        finally:
            db.close()

    @classmethod
    def add(cls, item: Product):
        db = cls.get_db()
        try:
            with db.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO products (title, description, price, rating, thumbnail) VALUES (%s, %s, %s, %s, %s)",
                    (item.title, item.description, item.price, item.rating, item.thumbnail),
                )
                db.commit()
                item.id = cursor.lastrowid
                return item
        except Exception as e:
            print(f"Error: {e}")
            return None
        finally:
            db.close()

    @classmethod
    def replace(cls, id: int, item: Product):
        db = cls.get_db()
        try:
            with db.cursor() as cursor:
                affected_rows = cursor.execute(
                    """UPDATE products SET title = %s, description = %s, price = %s, rating = %s, thumbnail = %s WHERE id = %s""",
                    (item.title, item.description, item.price, item.rating, item.thumbnail, id),
                )
                db.commit()
                if affected_rows > 0:
                    item.id = id
                    return item
                return None
        finally:
            db.close()

    @classmethod
    def delete(cls, id: int):
        db = cls.get_db()
        try:
            with db.cursor() as cursor:
                affected_rows = cursor.execute("DELETE FROM products WHERE id = %s", (id,))
                db.commit()
                return affected_rows > 0
        finally:
            db.close()

@app.get("/products")
async def get_products(skip: int = 0, limit: int = 10):
    products = Products.all()
    return {
        "products": products[skip:skip + limit],
        "total": len(products),
        "skip": skip,
        "limit": limit,
    }

@app.get("/products/{id}")
async def get_product(id: int):
    product = Products.get(id)
    if product:
        return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/products", status_code=201)
async def post_product(product: Product):
    result = Products.add(product)
    if result:
        return result
    raise HTTPException(status_code=400, detail="Gagal menambah product")

@app.put("/products/{id}")
async def put_product(id: int, product: Product):
    result = Products.replace(id, product)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{id}")
async def delete_product(id: int):
    if Products.delete(id):
        return {"message": "Product deleted"}
    raise HTTPException(status_code=404, detail="Product not found")