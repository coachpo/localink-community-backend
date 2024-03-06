import json

from flask import g

from controllers import LocationController
from models import Item
from utils import db, auth, image_upload


class ItemController:
    @classmethod
    def get_items(self):
        try:
            items = db.child("items").order_by_child("item_type").get().val()
            
            for item_id in items:
                items[item_id]["item_id"] = item_id
                location = LocationController.get_location_details(item_id)
                items[item_id]["location"] = location["address"]

            return {"items": items}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_item_details(self, item_id):
        try:
            item = db.child("items").child(item_id).get().val()

            if item:
                # Retrieve the location details of the item, and add it to the item object
                location = LocationController.get_location_details(item_id)
                item["location"] = location["address"]
                item["item_id"] = item_id

                return {"item": item}, 200
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_item(self, data):
        try:
            # Access form data directly from the Flask request object
            title = data.form.get("title")
            item_type = data.form.get("item_type")
            description = data.form.get("description")
            location = data.form.get("location")
            price = data.form.get("price")
            images = data.files.getlist("images")
            channel_id = data.form.get("channel_id")

            # Perform validation checks
            if not (title and item_type and description and location and images and channel_id):
                return {"error": "Missing required fields"}, 400

            uploaded_images = image_upload(images)

            # Create Location Document First
            response, error = LocationController.create_location_document(location)

            if error != 201:
                return {"error": str(e)}, 500

            # Create a new Item
            new_item = Item(
                item_type=item_type,
                title=title,
                description=description,
                posted_by=g.get("uid"),
                price=price,
                images=uploaded_images,
                channel_id=channel_id,
            ).model_dump()

            # Push the new item to the Firebase Realtime Database
            db.child("items").child(response["location_id"]).set(new_item)
            # Return success response
            return {
                "message": "Item posted successfully",
                "item": response["location_id"],
            }, 201

        except Exception as e:
            return {"error": str(e)}, 500
