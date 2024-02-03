from controllers import LocationController
from models import Item
from utils import db, auth


class ItemController:
    @classmethod
    def get_items(self, item_type):
        try:
            items = db.child("items").order_by_child("item_type").equal_to(item_type).get().val()
            return {"items": items}, 200
        except Exception as e:
            return {"error": str(e)}, 500
        
    @classmethod
    def get_item_details(self, item_id):
        try:
            item = db.child("items").child(item_id).get().val()

            if item:
                return {"item": item}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_item(self, data):
        try:
            # Create Location Document First
            response, error = LocationController.create_location_document(data["location"])

            if error == 500:
                return {"error": "Internal Server error"}, 500

            print(data)

            # Create a new Item
            new_item = Item(
                item_type = data["item_type"],
                title = data["title"],
                description = data["description"],
                images = data.get("images", [""]),
                location_id = response["location_id"],
                posted_by = auth.current_user["localId"],
                price = data.get("price", 0)
            ).model_dump()

            # Push the new item to the Firebase Realtime Database
            db.child("items").child(new_item["item_id"]).set(new_item)
            # Return success response
            return {
                "message": "Item posted successfully",
                "item": new_item["item_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
