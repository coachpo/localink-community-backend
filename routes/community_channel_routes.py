from flask_restful import Resource, reqparse
from middlewares import login_required
from controllers import CommunityChannelController

class JoiningRequestsResource(Resource):
    method_decorators = [login_required]

    def get(self, channel_id):
        return CommunityChannelController.get_joining_requests(channel_id)   

class JoiningRequestResource(Resource):
    method_decorators = [login_required]

    def put(self, request_id):
        return CommunityChannelController.approve_request(request_id)

class CommunityChannelResource(Resource):
    method_decorators = [login_required]

    def get(self, channel_id):
        return CommunityChannelController.get_channel_details(channel_id)
    
    def post(self, channel_id):
        return CommunityChannelController.request_to_join_channel(channel_id)
    
class CommunityChannelsResource(Resource):
    method_decorators = [login_required]

    # Define the parser as a class variable
    parser = reqparse.RequestParser()
    parser.add_argument('is_member', type=bool, required=True, choices=[True, False], help='is_member is required. Use True for user channels, False for all channels')

    def get(self):
        # Access the parser using the class variable
        args = CommunityChannelResource.parser.parse_args()

        is_member = args.get('is_member')

        if is_member:
            return CommunityChannelController.get_joined_channels()
        else:
            return CommunityChannelController.get_all_channels()
        
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("title", type=str, required=True, help="Title is required")
        parser.add_argument("description", type=str, required=True, help="Description is required")
        parser.add_argument("location", type=dict, required=True, help="Location is required")
        parser.add_argument('picture', type=str, required=False)
        args = parser.parse_args()

        response, status_code = CommunityChannelController.create_channel(args)

        return response, status_code
