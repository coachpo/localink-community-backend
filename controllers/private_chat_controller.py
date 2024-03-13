from html import escape

from flask import g

from models import UserPrivateChat, PrivateChatMessage
from utils import db, generate_timestamp, generate_uid


# template codes
class PrivateChatController:
    @classmethod
    def get_chats(cls):
        try:
            chats = db.child("private_chats").child(g.get("uid")).get().val()
            return {"chats": chats}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def dismiss_chat(cls, data):
        # dismiss a chat room
        try:
            receiver_id = data["receiver_id"]
            if receiver_id == g.get("uid"):
                return {"error": "You can't dismiss a chat room with yourself"}, 400
            db.child("private_chats").child(g.get("uid")).child(receiver_id).remove()
            db.child("private_chats").child(receiver_id).child(g.get("uid")).remove()
            return {"message": "Chat dismissed successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    # create a chat room
    @classmethod
    def create_chat(cls, data):
        # create a private chat room with receiver_ids
        try:
            # find the chat room if exists
            exist = db.child("private_chats").child(g.get("uid")).child(data["receiver_id"]).get().val()
            if exist:
                return {"message": "Chat already exists", "chat_id": exist["chat_id"]}, 200
            # create a new chat room
            receiver_id = data["receiver_id"]
            if receiver_id == g.get("uid"):
                return {"error": "You can't create a chat room with yourself"}, 400
            participants = [g.get("uid"), receiver_id]
            user_chat = UserPrivateChat(chat_id=generate_uid(), create_at=generate_timestamp(),
                                        participants=participants).model_dump()
            db.child("private_chats").child(g.get("uid")).child(receiver_id).set(user_chat)
            db.child("private_chats").child(receiver_id).child(g.get("uid")).set(user_chat)
            return {"message": "Chat created successfully", "chat_id": user_chat["chat_id"]}, 201
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_chat_messages(cls, chat_id, from_at, limit):
        try:
            # do we need to check if the user is a participant in the chat room?
            if not from_at:
                messages = (db.child("private_chat_messages").child(chat_id)
                            .order_by_child("timestamp").limit_to_last(limit).get().val())
            else:
                messages = (db.child("private_chat_messages").child(chat_id)
                            .order_by_child("timestamp").end_at(from_at).limit_to_last(limit).get().val())
            if messages:
                return {"messages": messages}, 200
            return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_message(cls, chat_id, message_data):
        # send messages to a chat room
        try:
            # check if the user is a participant in the chat room
            content = message_data["content"]
            message_data = PrivateChatMessage(sender_id=g.get("uid"),
                                              content=escape(content),
                                              timestamp=generate_timestamp()).model_dump()

            message = db.child("private_chat_messages").child(chat_id).push(
                message_data)  # using push to generate a unique id for the message
            message_id = message["name"]
            return {"message": "Message sent successfully", "message_id": message_id}, 201
        except Exception as e:
            return {"error": str(e)}, 500
