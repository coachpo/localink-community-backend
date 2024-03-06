from flask_restful import Resource, reqparse

from controllers import EventController
from middlewares import login_required


class EventResource(Resource):
    method_decorators = [login_required]

    def get(self, event_id):
        return EventController.get_event_details(event_id)


class EventsResource(Resource):
    method_decorators = [login_required]

    def get(self):
        return EventController.get_events()

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("name", type=str, required=True, help="Name is required")
        parser.add_argument("description", type=str, required=True, help="Description is required")
        parser.add_argument("date", type=str, required=True, help="Date is required")
        parser.add_argument("location", type=dict, required=True, help="Location is required")
        parser.add_argument("channel_id", type=str, required=True, help="Channel ID is required")

        args = parser.parse_args()

        response, status_code = EventController.post_event(args)
        return response, status_code
