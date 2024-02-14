from flask_restful import Resource, reqparse

from controllers import ChatController
from middlewares import login_required


# We need chat routes to be able to create, join, and send messages to chat rooms.
# We also need to be able to get all

class ChatsResource(Resource):
    method_decorators = [login_required]

    def get(self):
        # get all chats
        return ChatController.get_chats()

    def post(self):
        # create a chat room
        # we treat p2p chats as a special case of group chats
        parser = reqparse.RequestParser()
        parser.add_argument("name", type=str, required=True, help="Name is required")
        parser.add_argument("type", type=str, required=True, choices=["p2p", "group"],
                            help="Type is required, Options: p2p, group")
        parser.add_argument("receiver_ids", type=list, required=True,
                            help="Participant IDs is required, add the receivers' ids when creating it, "
                                 "don't add the owner's id",
                            location="json")
        return ChatController.create_chat(parser.parse_args())


class ChatResource(Resource):
    method_decorators = [login_required]

    def get(self, chat_id):
        # get chat details
        return ChatController.get_chat_details(chat_id)

    def put(self, chat_id):
        # join a chat room
        return ChatController.join_chat(chat_id)

    def delete(self, chat_id):
        # quit a chat room
        return ChatController.quit_chat(chat_id)


class ChatMessageResource(Resource):
    method_decorators = [login_required]

    def get(self, chat_id):
        # get messages history in a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("from_at", type=int, help="From_at is required", location="args", required=False,
                            default=None)
        parser.add_argument("limit", type=int, help="Limit is required", location="args", required=False, default=20)
        args = parser.parse_args()

        return ChatController.get_chat_messages(chat_id, args["from_at"], args["limit"])

    def post(self, chat_id):
        # send a message to a chat room
        parser = reqparse.RequestParser()
        parser.add_argument("text", type=str, required=True, help="Text is required")

        return ChatController.post_message(chat_id, parser.parse_args())
