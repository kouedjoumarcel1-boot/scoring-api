from models.review_model import ReviewModel
from views.json_view import JsonView

class ReviewController:

    @staticmethod
    def get_reviews(resource_type,resource_id):

        data=ReviewModel.get_reviews(resource_type,resource_id)

        return JsonView.render(data)


    @staticmethod
    def create_review(data):

        review=ReviewModel.create(
        data["resource_type"],
        data["resource_id"],
        data["rating"],
        data["comment"]
        )

        return JsonView.render(review)