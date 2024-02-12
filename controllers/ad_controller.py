from controllers import LocationController
from models.ad_model import AdvertisementModel
from utils import db, generate_uid


# template codes
class AdController:

    @classmethod
    def get_ads(cls):
        try:
            ads = db.child("advertisements").order_by_child("id").get().val()
            return {"ads": ads}
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_ad_detail(cls, ad_id):
        try:
            ad = db.child("advertisements").child(ad_id).get().val()
            if ad:
                return {"ad": ad}
            else:
                return {"error": "404 Not Found"}, 404
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def post_ad(cls, data):
        try:
            # Create Location Document First
            response, error = LocationController.create_location_document(data["location"])

            if error == 500:
                return {"error": "Internal Server error"}, 500
            # Access form data directly from the Flask request object
            title = data.get("title")
            description = data.get("description")
            image_url = data.get("image_url")
            category = data.get("category")
            start_date = data.get("start_date")
            end_date = data.get("end_date")
            tags = data.get("tags")

            # Create a new Event instance
            ad = AdvertisementModel(
                id=generate_uid(),
                title=title,
                description=description,
                image_url=image_url,
                category=category,
                start_date=start_date,
                end_date=end_date,
                tags=tags
            )
            new_ad = ad.model_dump()
            # Push the new item to the Firebase Realtime Database
            db.child("advertisements").child(new_ad["id"]).set(new_ad)
            # Return success response
            return {
                "message": "Ad posted successfully",
                "item": new_ad["id"],
            }, 201
        except Exception as e:
            return {"error": str(e)}, 500
