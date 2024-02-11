from utils import db


# template codes
class NotificationController:
    @classmethod
    def get_all_notifications(cls, user_id):
        result = {}
        errors = []

        try:
            user_notifications_result = cls.get_notifications_by_user(user_id)
            if "user_notifications" in user_notifications_result:
                result["user_notifications"] = user_notifications_result["user_notifications"]
            else:
                errors.append(user_notifications_result[0]["error"])
        except Exception as e:
            errors.append(str(e))

        try:
            system_notifications_result = cls.get_notifications_by_system()
            if "system_notifications" in system_notifications_result:
                result["system_notifications"] = system_notifications_result["system_notifications"]
            else:
                errors.append(system_notifications_result[0]["error"])
        except Exception as e:
            errors.append(str(e))

        if errors:
            if result:
                return result, {"errors": errors}, 500
            return {"errors": errors}, 500

        return result

    @classmethod
    def get_notifications_by_user(cls, user_id):
        try:
            notifications = db.child("notifications").order_by_child("user_id").equal_to(user_id).get().val()
            return {"user_notifications": notifications}
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_notifications_by_system(cls):
        try:
            notifications = db.child("notifications").order_by_child("user_id").equal_to("-1").get().val()
            return {"system_notifications": notifications}
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_notifications_by_id(cls, notification_id):
        try:
            notification = db.child("notifications").order_by_child("id").equal_to(notification_id).get().val()
            return {"notification": notification}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def get_notification_details(cls, notification_id):
        try:
            notification = db.child("notification").child(notification_id).get().val()
            if notification:
                return {"notification": notification}, 200
            else:
                return {"error": "404 Not Found"}, 404
            pass
        except Exception as e:
            return {"error": str(e)}, 500
