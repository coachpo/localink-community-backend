from models import LostAndFound
from utils import db, auth


class LostAndFoundController:
    @classmethod
    def get_lost_and_found_items(self):
        try:
            lost_and_found_items = db.child("lost_and_found_items").get()
            return {"lost_and_found_items": lost_and_found_items.val()}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_lost_and_found_item_details(self, item_id):
        try:
            lost_and_found_item = db.child("lost_and_found_item").child(item_id).get().val()

            if lost_and_found_item:
                return {"lost_and_found_item": lost_and_found_item}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_lost_and_found_item(self, data):
        try:
            title = data["title"]
            description = data["description"]
            location_id = data.get["location_id"]
            image = data.get("image", "")

            # Create a new LostAndFound Item
            new_item = LostAndFound(
                title = title,
                description=description,
                location_id = location_id,
                image = image,
                posted_by = auth.current_user["localId"],
            ).model_dump()

            # Push the new item to the Firebase Realtime Database
            db.child("lost_and_found_items").child(new_item["item_id"]).set(new_item)
            # Return success response
            return {
                "message": "Item posted successfully",
                "item": new_item["item_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
