from models import Location
from utils import db, auth, generate_uid


class LocationController:
    @classmethod
    def update_user_location(self, data):
        try:
            # Get the id of current user
            user_id = auth.current_user["localId"]

            location = Location(
                city = data["city"],
                zip_code = data["zip_code"],
                country = data["country"],
                latitude = data["latitude"],
                longitude = data["longitude"]
            ).model_dump()

            # Update or set the location data in the Firebase Realtime Database
            db.child("locations").child(user_id).set(location)

            return {"message": "User location updated successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def create_location_document(cls, data):
        try:
            # Validate incoming data
            if not all(key in data for key in ("city", "zip_code", "country", "latitude", "longitude")):
                return {"error": "Incomplete location data"}, 400

            # Generate location ID
            location_id = generate_uid()

            location = Location(
                city = data["city"],
                zip_code = data["zip_code"],
                country = data["country"],
                latitude = data["latitude"],
                longitude =data["longitude"]
            ).model_dump()

            db.child("locations").child(location_id).set(location)
            return {"location_id": location_id}, 201
        
        except KeyError as e:
            return {"error": f"Missing required field: {str(e)}"}, 400

        except Exception as e:
            return {"error": str(e)}, 500