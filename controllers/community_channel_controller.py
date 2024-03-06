from collections import OrderedDict
import json

from flask import g
from controllers import LocationController
from models import CommunityChannel, JoiningRequest, RequestStatus
from utils import db, auth, image_upload, fetch_channel_details, is_within_range

class CommunityChannelController:
    @classmethod
    def create_channel(self, data):
        try:
            # Access form data directly from the Flask request object
            title = data.form.get("title")
            description = data.form.get("description")
            picture = data.files.getlist("picture")
            location = data.form.get("location")
            user_id = g.get("uid")

            # Perform validation checks
            if not (title and description and location):
                return {"error": "Missing required fields"}, 400
            
            # Create location document
            response, error = LocationController.create_location_document(location)


            # If profile picture is attached, upload it to the storage bucket
            if picture:
                picture = image_upload(picture)[0]
            else:
                picture = ""

            if error == 500:
                return {"error": "Internal Server error"}, 500

            # Create a new channel document
            new_channel = CommunityChannel(
                title = title,
                description = description,
                picture = picture,
                created_by = user_id,
                geohash = response["geohash"],
                members = [user_id],
            ).model_dump()

            # Push the document to the database
            db.child("community_channels").child(response["location_id"]).set(new_channel)

            # Add the channel to the user's joined channels
            user_joined_channels = db.child("users").child(g.get("uid")).child("joined_channels").get().val()

            if user_joined_channels:
                user_joined_channels.append(response["location_id"])
                db.child("users").child(g.get("uid")).child("joined_channels").set(user_joined_channels)
            else:
                db.child("users").child(g.get("uid")).child("joined_channels").set([response["location_id"]])

            # Return success response
            return {
                "message": "Channel created successfully",
                "channel": response["location_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
    
    @classmethod
    def discover_channels(self):
        try:
            channels = db.child("community_channels").order_by_child("status").equal_to(True).get().val()
            user_geohash = db.child("users").child(g.get("uid")).child("geohash").get().val()

            marketplace_items = OrderedDict()
            giveaway_items = OrderedDict()
            lostfound_items = OrderedDict()
            events = OrderedDict()
            nearby_channels = OrderedDict()

            for channel_id in channels:
                channel_geohash = channels[channel_id]['geohash']
                
                if is_within_range(user_geohash, channel_geohash):
                    nearby_channels[channel_id] = channels[channel_id]
                    nearby_channels[channel_id]["channel_id"] = channel_id

                    if nearby_channels[channel_id]['members']:
                        nearby_channels[channel_id]['members'] = len(nearby_channels[channel_id]['members'])
                    else:
                        nearby_channels[channel_id]['members'] = 0

                    channel_items = db.child('items').order_by_child('channel_id').equal_to(channel_id).limit_to_first(5).get().val()
                    channel_events = db.child('events').order_by_child('channel_id').equal_to(channel_id).limit_to_first(5).get().val()

                    if channel_items:
                        for item_id in channel_items:
                            channel_items[item_id]["item_id"] = item_id
                            if channel_items[item_id]["item_type"] == 1:
                                marketplace_items[item_id] = channel_items[item_id]
                            elif channel_items[item_id]["item_type"] == 2:
                                giveaway_items[item_id] = channel_items[item_id]
                            else:
                                lostfound_items[item_id] = channel_items[item_id]

                    if channel_events:
                        for event_id in channel_events:
                            channel_events[event_id]["event_id"] = event_id
                            events[event_id] = channel_events[event_id]

            dashboard_data = {
                "channels": nearby_channels,
                "marketplace_items": marketplace_items,
                "giveaway_items": giveaway_items,
                "lostfound_items": lostfound_items,
                "events": events,
            }

            return {"dashboard_data": dashboard_data}, 200
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def get_joined_channels(self):
        try:
            joined_channels = []
            # Get the user's joined channels' ids
            if 'joined_channels' in auth.current_user:
                channel_ids = db.child("users").child(g.get("uid")).child("joined_channels").get().val()

                # Loop through the channel_ids and get the channel details
                for channel_id in channel_ids:
                    channel = db.child("community_channels").child(channel_id).get().val()
                    # If the channel exists and is active
                    if channel["status"]:
                        joined_channels.append(channel)

            return {"joined_channels": joined_channels}, 200
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def get_channel_details(self, channel_id):
        try:
            channel_details = fetch_channel_details(channel_id)

            if channel_details:
                return {"channel_details": channel_details}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def request_to_join_channel(self, channel_id):
        try:
            # Check if the user is already a member of the channel
            user_joined_channels = db.child("users").child(g.get("uid")).child("joined_channels").get().val()

            if user_joined_channels and channel_id in user_joined_channels:
                return {"error": "You are already a member of this channel"}, 400

            # Check if the user has already sent a request to join the channel            
            else:
                # Create composite key to check if the user has already sent a request to join the channel
                user_id = g.get("uid")
                channel_user_id = f"{channel_id}:{user_id}"

                joining_request = db.child("joining_requests").child(channel_user_id).get().val()

                if joining_request:
                    return {"error": "You have already sent a request to join this channel"}, 400
            
                else:
                    # Create a new JoiningRequest document
                    joining_request = JoiningRequest(
                        user_id = g.get("uid"),
                        channel_id = channel_id
                    ).model_dump()

                    # Push the document to the database
                    db.child("joining_requests").child(channel_user_id).set(joining_request)

                    # Return success response
                    return {
                        "message": "Request sent successfully"
                    }, 201

        except Exception as e:
            # Handle errors
            return {"error": str(e)}, 500
        
    @classmethod
    def get_joining_requests(self, channel_id):
        try:
            # If the current user has created the channel
            channel_details = db.child("community_channels").child(channel_id).get().val()

            # If the channel exists            
            if channel_details:
                if channel_details["created_by"] == g.get("uid"):
                    # Get all the joining requests for the channel
                    joining_requests = db.child("joining_requests").order_by_child('channel_id').equal_to(channel_id).get().val()
                    
                    return {"joining_requests": joining_requests}, 200
                else:
                    return {"error": "You are not authorized to view the joining requests"}, 403
                
            else:
                return {"error": "Invalid Channel ID"}, 404
                
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def approve_request(self, request_id):
        try:
            joining_request = db.child("joining_requests").child(request_id).get().val()
            
            if joining_request:
                user_id = joining_request["user_id"]
                channel_id = joining_request["channel_id"]

                user_joined_channels = db.child("users").child(user_id).child("joined_channels").get().val()
                channel_details = db.child("community_channels").child(channel_id).get().val()

                # If the current user has created the channel
                if channel_details["created_by"] == g.get("uid"):
                    # If the request is already approved
                    if joining_request["request_status"] == RequestStatus.ACCEPTED:
                        return {"error": "Request has already been approved"}, 400

                    else:
                        # Update the request status to "ACCEPTED"
                        db.child("joining_requests").child(request_id).child("request_status").set(RequestStatus.ACCEPTED)

                        # If the user has already joined some channels
                        if user_joined_channels:
                            user_joined_channels.append(channel_id)
                            db.child("users").child(user_id).child("joined_channels").set(user_joined_channels)
                        else:
                            db.child("users").child(user_id).child("joined_channels").set([channel_id])

                        # Add the user to the channel's 
                        channel_members = channel_details["members"]
                        channel_members.append(user_id)
                        db.child("community_channels").child(channel_id).child("members").set(channel_members)

                        return {"message": "Request approved successfully"}, 200
                
                else:
                    return {"error": "You are not authorized to approve this request"}, 403
            
            else:
                return {"error": "404 Not Found"}, 404
        
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def join_channel(self, channel_id):
        # Check if the user is already a member of the channel
        user_joined_channels = db.child("users").child(g.get("uid")).child("joined_channels").get().val()

        if user_joined_channels and channel_id in user_joined_channels:
            return {"error": "You are already a member of this channel"}, 400
        
        channel_details = db.child("community_channels").child(channel_id).get().val()

        if channel_details:       
            user_id = g.get("uid")

            user_joined_channels = db.child("users").child(user_id).child("joined_channels").get().val()
            
            if not user_joined_channels:
                user_joined_channels = []

            user_joined_channels.append(channel_id)
            db.child("users").child(user_id).child("joined_channels").set(user_joined_channels)

            updated_members_list = channel_details["members"]
            updated_members_list.append(user_id)

            db.child("community_channels").child(channel_id).child("members").set(updated_members_list)

            channel_details = fetch_channel_details(channel_id)

            return {"message":"You are now a member of this community!",
                    "channel_details": channel_details}, 201
            
        return {"error": "Invalid Channel ID"}, 400