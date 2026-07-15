from fastapi import APIRouter, HTTPException
from src.utils.utils import get_all_products, create_product
from src.dtos.productSchema import CreateProduct, UpdateProduct

productRoutes = APIRouter()


@productRoutes.get("/")
def getAllProducts(product_id: int = None):
    allProducts = get_all_products()
    if not product_id:
        return allProducts

    for product in allProducts:
        if product["id"] == product_id:
            return product
    return HTTPException(status_code=400, detail={"message": "Product id not exist."})


@productRoutes.get("/{id}")
def getOneProduct(id: int):
    allProducts = get_all_products()
    for product in allProducts:
        if product["id"] == id:
            return product
    return HTTPException(status_code=400, detail={"message": "Product id not exist."})


@productRoutes.post("/create")
def createNewProduct(product: CreateProduct):
    products = get_all_products()

    product = product.model_dump()  # convert product to dictionary
    next_id = max(p["id"] for p in products) + 1
    product["id"] = next_id

    products.append(product)
    create_product(products)

    return {"messsage": "New product created successfully!"}


@productRoutes.put("/update/{id}")
def updateProduct(product: UpdateProduct, id: int = None):
    if not id:
        return HTTPException(
            status_code=400, detail={"error": "Product id is required."}
        )

    allProducts = getAllProducts()
    for index, p in enumerate(allProducts):
        if p["id"] == id:

            changes = {}
            for k, v in product.model_dump().items():
                if v is not None:
                    changes[k] = v

            allProducts[index] = {"id": id, **p, **changes}
            create_product(allProducts)
            return {"message": "Product updated successfully!"}

    return HTTPException(status_code=400, detail={"message": "Product ID not found!"})


@productRoutes.delete("/delete/{id}")
def deleteProduct(id: int = None):
    if not id:
        return HTTPException(
            status_code=400, detail={"error": "Product id is required."}
        )

    allProducts = getAllProducts()
    for index, p in enumerate(allProducts):
        if p["id"] == id:
            allProducts.pop(index)
            create_product(allProducts)
            return {"message": "Product deleted successfully!"}

    return HTTPException(status_code=400, detail={"message": "Product ID not found!"})
