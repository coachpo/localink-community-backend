from flask_restful import Resource, reqparse

import utils
from controllers import PrivateChatController
from middlewares import login_required


class PrivateChatsResource(Resource):
    method_decorators = [login_required]

    def get(self):
        # get all chats
        return PrivateChatController.get_chats()

    def post(self):
        # create a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("receiver_id", type=str, required=True,
                            help="Participant ID is required",
                            location="json")
        return PrivateChatController.create_chat(parser.parse_args())

    def delete(self):
        # dismiss a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("receiver_id", type=str, required=True,
                            help="Chat ID is required",
                            location="json")
        return PrivateChatController.dismiss_chat(parser.parse_args())


class PrivateChatMessageResource(Resource):
    method_decorators = [login_required]

    def get(self, chat_id):
        # get messages history in a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("from_at", type=int, help="From_at is required", location="args", required=False,
                            default=utils.generate_timestamp())
        parser.add_argument("limit", type=int, help="Limit is required", location="args", required=False, default=20)
        args = parser.parse_args()

        return PrivateChatController.get_chat_messages(chat_id, args["from_at"], args["limit"])

    def post(self, chat_id):
        # send a message to a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("content", type=str, required=True, help="Text is required")

        return PrivateChatController.post_message(chat_id, parser.parse_args())
