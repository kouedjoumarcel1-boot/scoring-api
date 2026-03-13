from models.product_model import ProductModel
from views.json_view import JsonView

class ProductController:

    @staticmethod
    def list_products():

        data=ProductModel.get_all()

        return JsonView.render(data)


    @staticmethod
    def get_product(id):

        data=ProductModel.get_by_id(id)

        return JsonView.render(data)


    @staticmethod
    def create_product(data):

        product=ProductModel.create(data["name"],data["price"])

        return JsonView.render(product)


    @staticmethod
    def update_product(id,data):

        product=ProductModel.update(id,data["name"],data["price"])

        return JsonView.render(product)


    @staticmethod
    def delete_product(id):

        result=ProductModel.delete(id)

        return JsonView.render(result)