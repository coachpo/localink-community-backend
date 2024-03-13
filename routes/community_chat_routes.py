from flask_restful import Resource, reqparse

import utils
from controllers import CommunityChatController
from middlewares import login_required


class CommunityChatResource(Resource):
    method_decorators = [login_required]

    # join the community chat
    def put(self, community_id):
        return CommunityChatController.join_chat(community_id)


class CommunityChatMessageResource(Resource):
    method_decorators = [login_required]

    def get(self, community_id):
        # get messages history in a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("from_at", type=int, help="From_at is required", location="args", required=False,
                            default=utils.generate_timestamp())
        parser.add_argument("limit", type=int, help="Limit is required", location="args", required=False, default=20)
        args = parser.parse_args()

        return CommunityChatController.get_chat_messages(community_id, args["from_at"], args["limit"])

    def post(self, community_id):
        # send a message to a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("content", type=str, required=True, help="Text is required")

        return CommunityChatController.post_message(community_id, parser.parse_args())
