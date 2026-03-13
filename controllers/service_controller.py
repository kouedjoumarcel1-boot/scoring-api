from models.service_model import ServiceModel
from views.json_view import JsonView

class ServiceController:

    @staticmethod
    def list_services():

        data=ServiceModel.get_all()

        return JsonView.render(data)


    @staticmethod
    def create_service(data):

        service=ServiceModel.create(data["name"])

        return JsonView.render(service)