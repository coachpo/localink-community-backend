from flask import request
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
        return CommunityChannelController.join_channel(channel_id)
    
class CommunityChannelsResource(Resource):
    method_decorators = [login_required]

    def get(self):
        return CommunityChannelController.discover_channels()
        
    def post(self):
        response, status_code = CommunityChannelController.create_channel(request)
        return response, status_code
