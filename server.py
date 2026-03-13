from http.server import BaseHTTPRequestHandler,HTTPServer
import json

from controllers.product_controller import ProductController
from controllers.service_controller import ServiceController
from controllers.restaurant_controller import RestaurantController
from controllers.review_controller import ReviewController


class APIHandler(BaseHTTPRequestHandler):


    def do_GET(self):

        if self.path=="/products":

            self.send_response(200)
            self.end_headers()

            self.wfile.write(ProductController.list_products())


        elif self.path=="/services":

            self.send_response(200)
            self.end_headers()

            self.wfile.write(ServiceController.list_services())


        elif self.path=="/restaurants":

            self.send_response(200)
            self.end_headers()

            self.wfile.write(RestaurantController.list_restaurants())


        elif self.path.startswith("/reviews/"):

            parts=self.path.split("/")

            resource_type=parts[2]
            resource_id=int(parts[3])

            self.send_response(200)
            self.end_headers()

            self.wfile.write(
            ReviewController.get_reviews(resource_type,resource_id)
            )


    def do_POST(self):

        content_length=int(self.headers["Content-Length"])
        body=self.rfile.read(content_length)

        data=json.loads(body)


        if self.path=="/products":

            self.send_response(201)
            self.end_headers()

            self.wfile.write(
            ProductController.create_product(data)
            )


        elif self.path=="/services":

            self.send_response(201)
            self.end_headers()

            self.wfile.write(
            ServiceController.create_service(data)
            )


        elif self.path=="/restaurants":

            self.send_response(201)
            self.end_headers()

            self.wfile.write(
            RestaurantController.create_restaurant(data)
            )


        elif self.path=="/reviews":

            self.send_response(201)
            self.end_headers()

            self.wfile.write(
            ReviewController.create_review(data)
            )


    def do_PUT(self):

        if self.path.startswith("/products/"):

            id=int(self.path.split("/")[2])

            content_length=int(self.headers["Content-Length"])
            body=self.rfile.read(content_length)

            data=json.loads(body)

            self.send_response(200)
            self.end_headers()

            self.wfile.write(
            ProductController.update_product(id,data)
            )


    def do_DELETE(self):

        if self.path.startswith("/products/"):

            id=int(self.path.split("/")[2])

            self.send_response(200)
            self.end_headers()

            self.wfile.write(
            ProductController.delete_product(id)
            )


server=HTTPServer(("localhost",8000),APIHandler)

print("API running on http://localhost:8000")

server.serve_forever()