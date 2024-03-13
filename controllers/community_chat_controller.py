from html import escape

from flask import g

from models import CommunityChatMessage
from utils import db, generate_timestamp


# template codes
class CommunityChatController:

    @classmethod
    def join_chat(cls, community_id):
        try:
            chat = db.child("community_chats").child(community_id).get().val()

            if not chat:
                # Create a new chat room if it does not exist
                chat = {"participant_ids": [g.get("uid")]}
                db.child("community_chats").child(community_id).set(chat)
            else:
                uid = g.get("uid")
                participants = chat.get("participant_ids", [])
                if uid not in participants:
                    participants.append(uid)
                    db.child("community_chats").child(community_id).child("participant_ids").set(participants)
            return {"message": "Chat joined successfully"}, 204
        except Exception as e:
            # Consider catching more specific exceptions to handle known failure modes better
            return {"error": str(e)}, 500

    @classmethod
    def get_chat_messages(cls, community_id, from_at, limit):
        try:
            # do we need to check if the user is a participant in the chat room?
            if not from_at:
                messages = (db.child("community_chat_messages").child(community_id)
                            .order_by_child("timestamp").limit_to_last(limit).get().val())
            else:
                messages = (db.child("community_chat_messages").child(community_id)
                            .order_by_child("timestamp").end_at(from_at).limit_to_last(limit).get().val())
            if messages:
                return {"messages": messages}, 200
            return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_message(cls, community_id, message_data):
        # send messages to a chat room
        try:
            content = message_data["content"]
            if not content:
                return {"error": "Message content is required"}, 400
            message_data = CommunityChatMessage(
                content=escape(content),
                sender_id=g.get("uid"),
                timestamp=generate_timestamp()).model_dump()

            # using push to generate a unique id for the message
            message = db.child("community_chat_messages").child(community_id).push(message_data)
            message_id = message["name"]
            return {"message": "Message sent successfully", "message_id": message_id}, 201
        except Exception as e:
            return {"error": str(e)}, 500
