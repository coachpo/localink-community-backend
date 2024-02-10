from controllers import LocationController
from models import CommunityChannel
from utils import db, auth


class CommunityChannelController:
    @classmethod
    def create_channel(self, data):
        try:
            # Create Location Document First
            response, error = LocationController.create_location_document(data["location"])

            if error == 500:
                return {"error": "Internal Server error"}, 500

            # Create a new Item
            new_channel = CommunityChannel(
                title = data["title"],
                description = data["description"],
                picture = data.get("picture", ""),
                created_by = auth.current_user["localId"]
            ).model_dump()

            # Push the new item to the Firebase Realtime Database
            db.child("community_channels").child(response["location_id"]).set(new_channel)
            # Return success response
            return {
                "message": "Channel created successfully",
                "channel": response["location_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
    
    @classmethod
    def join_channel(self, channel_id):
        try:
            # Get the user's joined channels' ids
            print(auth.current_user)
            
            user_data = db.child("users").child(auth.current_user["localId"]).get().val()

            if 'joined_channels' in user_data.keys():
                channel_ids = user_data["joined_channels"]
            else:
                channel_ids = {}

            # Check if the user is already a member of the channel
            if channel_id in channel_ids.keys():
                return {"error": "User is already a member of this channel"}, 400

            # Add the channel_id to the user's joined_channels
            channel_ids[channel_id] = True

            # Update the user's joined_channels
            db.child("users").child(auth.current_user["localId"]).update({"joined_channels": channel_ids})
            db.child("community_channels").child(channel_id).child("members").child(auth.current_user["localId"]).set(True)

            return {"message": "User joined channel successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_all_channels(self):
        try:
            community_channels = db.child("community_channels").get().val()
            return {"community_channels": community_channels}, 200
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def get_joined_channels(self):
        try:
            joined_channels = []
            # Get the user's joined channels' ids
            if 'joined_channels' in auth.current_user:
                channel_ids = auth.current_user["joined_channels"]

                # Loop through the channel_ids and get the channel details
                for channel_id in channel_ids:
                    channel = db.child("community_channels").child(channel_id).get().val()
                    joined_channels.append(channel)

            return {"joined_channels": joined_channels}, 200
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def get_channel_details(self, item_id):
        try:
            channel_details = db.child("community_channels").child(item_id).get().val()

            if channel_details:
                return {"channel": channel_details}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500
