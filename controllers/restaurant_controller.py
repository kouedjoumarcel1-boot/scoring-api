from models.restaurant_model import RestaurantModel
from views.json_view import JsonView

class RestaurantController:

    @staticmethod
    def list_restaurants():

        data=RestaurantModel.get_all()

        return JsonView.render(data)


    @staticmethod
    def create_restaurant(data):

        restaurant=RestaurantModel.create(data["name"])

        return JsonView.render(restaurant)