from flask import g
from flask_restful import Resource

from controllers import NotificationController
from middlewares import login_required


class NotificationResource(Resource):
    method_decorators = [login_required]

    def get(self, notification_id):
        return NotificationController.get_notifications_by_id(notification_id)


class NotificationsResource(Resource):
    method_decorators = [login_required]

    def get(self):
        return NotificationController.get_all_notifications(g.get("uid"))
