from models import MarketplaceItem
from utils import db, auth


class MarketplaceController:
    @classmethod
    def get_marketplace_items(self):
        try:
            marketplace_items = db.child("marketplace_items").get()
            return {"marketplace_items": marketplace_items.val()}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_marketplace_item_details(self, item_id):
        try:
            marketplace_item = db.child("marketplace_items").child(item_id).get().val()

            if marketplace_item:
                return {"marketplace_item": marketplace_item.val()}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_marketplace_item(self, data):
        try:
            title = data["title"]
            description = data["description"]
            price = data["price"]
            location_id = data.get("location_id", "")
            images = data.get("images", [])

            # Create a new MarketplaceItem
            new_item = MarketplaceItem(
                title=title,
                description=description,
                price=price,
                location_id=location_id,
                images=images,
                user_id=auth.current_user["localId"],
            ).model_dump()

            # Push the new item to the Firebase Realtime Database
            db.child("marketplace_items").child(new_item["item_id"]).set(new_item)
            # Return success response
            return {
                "message": "Marketplace item posted successfully",
                "item": new_item["item_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
