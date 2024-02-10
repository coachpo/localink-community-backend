from flask_restful import Resource, reqparse

from controllers import EventController
from middlewares import login_required


class EventResource(Resource):
    method_decorators = [login_required]

    def get(self, event_id):
        return EventController.get_event_details(event_id)


class EventsResource(Resource):
    method_decorators = [login_required]

    # Define the parser as a class variable
    parser = reqparse.RequestParser()
    parser.add_argument('date', type=str, required=True,
                        help='date is required. Use the date in the format YYYYMMDD. Example: 20210901')

    def get(self):
        args = EventsResource.parser.parse_args()
        date = args.get('date')
        return EventController.get_events(date)

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("name", type=str, required=True, help="Name is required")
        parser.add_argument("description", type=str, required=True, help="Description is required")
        parser.add_argument("date", type=str, required=True, help="Date is required")
        parser.add_argument("location", type=dict, required=True, help="Location is required")

        args = parser.parse_args()

        response, status_code = EventController.post_event(args)
        return response, status_code
