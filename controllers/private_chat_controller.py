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
            receiver_id = data["receiver_id"]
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
            # check if the user is a participant in the chat room
            user_chat = db.child("user_chats").child(g.get("uid")).child(chat_id).get().val()
            if user_chat:
                messages = db.child("chat_messages").child(chat_id).order_by_child("timestamp").start_at(
                    from_at).limit_to_last(limit).get().val()
                return {"messages": messages}, 200
            return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_message(cls, chat_id, message_data):
        # send messages to a chat room
        try:
            # check if the user is a participant in the chat room
            content = message_data["text"]
            message_data = PrivateChatMessage(sender_id=g.get("uid"), content=escape(content),
                                              timestamp=generate_timestamp()).model_dump()

            message = db.child("chat_messages").child(chat_id).push(
                message_data)  # using push to generate a unique id for the message
            message_id = message["name"]
            return {"message": "Message sent successfully", "message_id": message_id}, 201
        except Exception as e:
            return {"error": str(e)}, 500
