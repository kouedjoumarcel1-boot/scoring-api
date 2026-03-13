import json

class JsonView:

    @staticmethod
    def render(data):

        return json.dumps(
            data,
            indent=4
        ).encode()