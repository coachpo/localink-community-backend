from controllers import LocationController
from models import Event
from utils import db, auth
from utils import generate_timestamp, generate_uid


# template codes
class EventController:
    @classmethod
    def get_events(cls, date):
        try:
            # Get all events filter by date,
            # plz notice that the date means events are all in the day no matter the time
            events = db.child("events").order_by_child("date").equal_to(date).get().val()
            return {"events": events}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_event_details(cls, event_id):
        try:
            event = db.child("events").child(event_id).get().val()
            if event:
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

            if error == 500:
                return {"error": "Internal Server error"}, 500

            # Create a new Event instance
            event = Event(event_id=generate_uid(), name=data["name"], description=data["description"],
                          date=data["date"],
                          created_by=auth.current_user["localId"], created_at=generate_timestamp())
            # print(hash(event))
            print(event)
            new_event = event.model_dump()

            # Push the new item to the Firebase Realtime Database
            db.child("events").child(new_event["event_id"]).set(new_event)
            # Return success response
            return {
                "message": "Event posted successfully",
                "item": new_event["event_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
        pass
