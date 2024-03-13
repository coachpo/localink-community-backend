from html import escape

from flask import g

from models import CommunityChatMessage
from utils import db, generate_timestamp


# template codes
class CommunityChatController:

    @classmethod
    def join_chat(cls, community_id):
        # it is an idempotent function, so we don't need to check if the user is already a participant
        chat = db.child("chats").child(community_id).get().val()
        if not chat:
            return {"error": "Chat room does not exist"}, 404
        try:
            # add the query cache in the future in case the data is too large
            participants = chat.get("participant_ids", [])
            if g.get("uid") not in participants:
                # if the user already a participant, do nothing
                # else update the chat room's participant list
                new_ids = list(db.child("chats").child(community_id).child("participant_ids").get().val()) + [
                    g.get("uid")]
                db.child("chats").child(community_id).update({"participant_ids": new_ids})
            return {"message": "Chat joined successfully"}, 204
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_chat_messages(cls, community_id, from_at, limit):
        try:
            messages = db.child("chat_messages").child(community_id).order_by_child("timestamp").start_at(
                from_at).limit_to_last(limit).get().val()
            if messages:
                return {"messages": messages}, 200
            return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_message(cls, community_id, message_data):
        # send messages to a chat room
        try:
            content = message_data["text"]
            if not content:
                return {"error": "Message content is required"}, 400
            message_data = CommunityChatMessage(community_id=community_id,
                                                text=escape(content),
                                                sender_id=g.get("uid"),
                                                timestamp=generate_timestamp()).model_dump()

            # using push to generate a unique id for the message
            message = db.child("community_chat_messages").child(community_id).push(message_data)
            message_id = message["name"]
            return {"message": "Message sent successfully", "message_id": message_id}, 201
        except Exception as e:
            return {"error": str(e)}, 500
