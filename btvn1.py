# Lí do khi gọi GET /products/1 thì api trả về 404 not found: Do endpoint đang để là product_id. Khi đối chiếu product_id = 1 dẫn đến lỗi not found
# Dòng code khai báo sai @app.get("/products/product_id")
# Lí do /products/product_id không phải là Path Parameter: Path prameter có biến tham chiếu nằm trong dấu {} --> Nếu viết không có kí hiệu này thì hệ thống sẽ tựu hiểu là cố định
# endpoint sửa đúng là /product/{product_id}

from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")