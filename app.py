from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuracion de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///libreria.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# MODELO PRODUCTO LIBRERIA
class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"Producto('{self.name}', Precio: Bs.{self.price}, Stock: {self.stock})"

# CREAR TABLAS
def init_db():
    with app.app_context():
        db.create_all()
        print('Tablas creadas')

# INSERTAR 3 PRODUCTOS
# INSERTAR 3 PRODUCTOS
def insert_products():
    with app.app_context():
        producto1 = Product(name="El alquimista", price=120.00, stock=15)
        producto2 = Product(name="Cien años de soledad", price=95.50, stock=20)
        producto3 = Product(name="La sombra del viento", price=110.00, stock=7)

        db.session.add(producto1)
        db.session.add(producto2)
        db.session.add(producto3)

        db.session.commit()
        print('Productos insertados')


# CONSULTAR PRODUCTOS
def query_products():
    with app.app_context():
        print("\nLISTA DE LIBROS:")
        productos = Product.query.all()
        for item in productos:
            print(item)

# ACTUALIZAR PRODUCTO
def update_product():
    with app.app_context():
        print("\nActualizacion de producto")
        producto = Product.query.filter_by(id=2).first()

        if producto:
            producto.name = "Cien años de soledad (Edicion Especial)"
            producto.price = 75.00
            db.session.commit()
            print('Producto actualizado')
        else:
            print("Producto no encontrado")

# ELIMINAR PRODUCTO
def delete_product():
    with app.app_context():
        producto = Product.query.filter_by(id=3).first()

        if producto:
            db.session.delete(producto)
            db.session.commit()
            print("Producto eliminado")
        else:
            print("Producto no encontrado")

# EJECUCION PRINCIPAL
if __name__ == "__main__":
    init_db()
    insert_products()
    query_products()
    update_product()
    query_products()
    delete_product()
    query_products()
    
