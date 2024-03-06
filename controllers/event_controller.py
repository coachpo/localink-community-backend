from flask import g
from controllers import LocationController
from models import Event
from utils import db, auth


# template codes
class EventController:
    @classmethod
    def get_events(cls):
        try:
            # Get all events filter by date,
            # plz notice that the date means events are all in the day no matter the time
            events = db.child("events").order_by_child("date").get().val()

            if events:
                for event_id in events:
                    location = LocationController.get_location_details(event_id)
                    events[event_id]["event_id"] = event_id
                    events[event_id]["location"] = location["address"]

            return {"events": events}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_event_details(cls, event_id):
        try:
            event = db.child("events").child(event_id).get().val()
            if event:
                # Retrieve the location details of the item, and add it to the item object
                location = LocationController.get_location_details(event_id)
                event["location"] = location["address"]
                event["event_id"] = event_id

                return {"event": event}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_event(cls, data):
        try:
            # Create Location Document First
            response, error = LocationController.create_location_document(data["location"])

            if error != 201:
                return {"error": str(e)}, 500

            # Create a new Event instance
            new_event = Event(
                name=data["name"],
                description=data["description"],
                date=data["date"],
                created_by=g.get("uid"),
                channel_id=data["channel_id"]
            ).model_dump()

            # Push the new item to the Firebase Realtime Database
            db.child("events").child(response["location_id"]).set(new_event)
            # Return success response
            return {
                "message": "Event posted successfully",
                "event": response["location_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
