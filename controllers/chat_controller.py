from html import escape

from models import ChatMessage, Chat, UserChat
from utils import db, auth, generate_timestamp, generate_uid


# template codes
class ChatController:
    @classmethod
    def get_chats(cls):
        try:
            # Get all chats except the ones the user has quit
            chats = db.child("user_chats").child(auth.current_user["localId"]).order_by_child("status").equal_to(
                "active").get().val()
            return {"chats": chats}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_chat_details(cls, chat_id):
        try:
            chat = db.child("chats").child(chat_id).get().val()
            if chat:
                return {"chat": chat}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def join_chat(cls, chat_id):
        # check if the chat exists
        chat = db.child("chats").child(chat_id).get().val()
        if not chat:
            return {"error": "Chat room does not exist"}, 404
        try:
            # check if the user is a participant in the chat room
            user_chats = db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).get().val()
            if user_chats and user_chats["status"] == "active":
                return {"error": "You are already a participant in this chat room"}, 400
            # update the user's status in the chat room
            if user_chats:
                db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).update(
                    {"status": "active", "joined_at": generate_timestamp()})
            else:
                # Add the chat room to the user's chat list if the user is not already a participant
                db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).set(UserChat(
                    chat_id=chat_id,
                    joined_at=generate_timestamp(),
                    status="active"
                ).model_dump())

            # update the chat room's participant list
            new_ids = list(db.child("chats").child(chat_id).child("participant_ids").get().val()) + [
                auth.current_user["localId"]]
            db.child("chats").child(chat_id).update({"participant_ids": new_ids})
            return {"message": "Chat joined successfully"}, 200
        except Exception as e:
            # rollback the user's chat list
            db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).remove()
            # rollback the chat room's participant list
            db.child("chats").child(chat_id).update({"participant_ids": db.child("chats").child(
                chat_id).child("participant_ids").get().val()[:-1]})
            return {"error": str(e)}, 500

    # create a chat room
    @classmethod
    def create_chat(cls, data):
        chat = None
        try:
            # Create a new chat room, if the chat room is a group chat, add the participants
            # if it is a p2p chat room, add the owner and the participant, and don't allow more participants
            if data["type"] == "p2p":
                # we ues the first of receiver's id to create the p2p chat room
                chat = Chat(chat_id=generate_uid(), name=data["name"], type=data["type"],
                            participant_ids=[auth.current_user["localId"], data["receiver_ids"][0]],
                            owner_id=auth.current_user["localId"],
                            created_at=generate_timestamp(),
                            updated_at=generate_timestamp()).model_dump()
            elif data["type"] == "group":
                chat = Chat(chat_id=generate_uid(), name=data["name"], type=data["type"],
                            participant_ids=[auth.current_user["localId"]] + data["receiver_ids"],
                            owner_id=auth.current_user["localId"],
                            created_at=generate_timestamp(),
                            updated_at=generate_timestamp()).model_dump()

            else:
                return {"error": "Invalid chat type"}, 400
            # Create the chat room
            db.child("chats").child(chat["chat_id"]).set(chat)
            chat_id = chat["chat_id"]
            # Add the chat room to the user's chat list
            db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).set(UserChat(
                chat_id=chat_id,
                joined_at=generate_timestamp(),
                status="active",
                owner=True
            ).model_dump())
            # add the chat room to each participant's chat list
            for receiver in data["receiver_ids"]:
                db.child("user_chats").child(receiver).child(chat_id).set(UserChat(
                    chat_id=chat_id,
                    joined_at=generate_timestamp(),
                    status="active",
                    owner=False
                ).model_dump())

            return {"message": "Chat created successfully", "chat_id": chat_id}, 201
        except Exception as e:
            if chat:
                # rollback the chat room
                db.child("chats").child(chat["chat_id"]).remove()
                # rollback the user's chat list
                db.child("user_chats").child(auth.current_user["localId"]).child(chat["chat_id"]).remove()
            return {"error": str(e)}, 500

    @classmethod
    def get_chat_messages(cls, chat_id, from_at, limit):
        try:
            # check if the user is a participant in the chat room
            user_chat = db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).get().val()
            if user_chat and user_chat["status"] == "active":
                # get messages history in a chat room
                if from_at and from_at >= user_chat["joined_at"]:
                    # if from_at is provided and larger than join_at, get messages after from_at
                    messages = db.child("chat_messages").child(chat_id).order_by_child("timestamp").start_at(
                        from_at).limit_to_last(limit).get().val()
                else:
                    # get the last limit messages
                    messages = db.child("chat_messages").child(chat_id).order_by_child("timestamp").start_at(
                        user_chat["joined_at"]).limit_to_last(
                        limit).get().val()
                return {"messages": messages}, 200

            return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_message(cls, chat_id, message_data):
        # send messages to a chat room
        try:
            # check if the user is a participant in the chat room
            chat = db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).get().val()
            if not chat or chat["status"] != "active":
                return {"error": "You are not a participant in this chat room"}, 400

            content = message_data["text"]
            if not content:
                return {"error": "Message content is required"}, 400
            message_data = ChatMessage(chat_id=chat_id, text=escape(content),
                                       sender_id=auth.current_user["localId"],
                                       timestamp=generate_timestamp(),
                                       message_id=generate_uid()).model_dump()

            message = db.child("chat_messages").child(chat_id).push(
                message_data)  # using push to generate a unique id for the message
            message_id = message["name"]
            return {"message": "Message sent successfully", "message_id": message_id}, 201
        except Exception as e:
            return {"error": str(e)}, 500

    # quit a chat room
    @classmethod
    def quit_chat(cls, chat_id):
        try:
            # check if the chat room exists
            chat = db.child("chats").child(chat_id).get().val()
            if not chat:
                return {"error": "Chat room does not exist"}, 404
            # check if the user is a participant in the chat room
            user_chats = db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).get().val()
            if not user_chats or user_chats["status"] != "active":
                return {"error": "You are not a participant in this chat room"}, 400
            # update the user's chat list and check if the user is the owner of the chat room
            if db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).get().val()["owner"]:
                return {"error": "You can't quit a chat room you created"}, 400
            # update the user's chat list
            db.child("user_chats").child(auth.current_user["localId"]).child(chat_id).update({"status": "quit"})
            # remove the user from the chat room's participant list
            participants = db.child("chats").child(chat_id).child("participant_ids").get().val()
            participants.remove(auth.current_user["localId"])
            db.child("chats").child(chat_id).update({"participant_ids": participants})
            return {"message": "Chat deleted successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 500
