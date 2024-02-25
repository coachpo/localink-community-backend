from flask_restful import Api

from .ad_routes import AdResource, AdsResource
from .user_routes import GoogleLoginResource, SignUpResource, LoginResource, DashboardResource, UserResource
from .chat_routes import ChatResource, ChatsResource, ChatMessageResource
from .community_channel_routes import CommunityChannelResource, CommunityChannelsResource, JoiningRequestResource, JoiningRequestsResource
from .event_routes import EventResource, EventsResource
from .item_routes import ItemResource, ItemsResource
from .location_routes import LocationResource
from .notification_routes import NotificationResource, NotificationsResource

api = Api()

api.add_resource(SignUpResource, '/users/signup')
api.add_resource(LoginResource, '/users/login')
# api.add_resource(GoogleLoginResource, '/users/login/google')
api.add_resource(LocationResource, '/users/location')
api.add_resource(DashboardResource, '/users/dashboard')
api.add_resource(UserResource, '/users/profile')
api.add_resource(ItemsResource, '/items')
api.add_resource(ItemResource, '/items/<item_id>')
api.add_resource(CommunityChannelsResource, '/community/channels')
api.add_resource(CommunityChannelResource, '/community/channels/<channel_id>')
api.add_resource(JoiningRequestsResource, '/community/channels/<channel_id>/requests')
api.add_resource(JoiningRequestResource, '/community/channels/requests/<request_id>')
api.add_resource(EventsResource, '/events')
api.add_resource(EventResource, '/events/<event_id>')
api.add_resource(NotificationsResource, '/notifications')
# don't need to get a single notification since '/notifications' will return all notifications
# api.add_resource(NotificationResource, '/notifications/<notification_id>')
api.add_resource(AdsResource, '/ads')
api.add_resource(AdResource, '/ads/<ad_id>')
# Chatroom
api.add_resource(ChatsResource, '/chat')
api.add_resource(ChatResource, '/chat/<chat_id>')
# load latest 20 messages by default
api.add_resource(ChatMessageResource, '/chat/<chat_id>/messages')


def initialize_routes(app, url_prefix=None):
    if url_prefix:
        api.prefix = url_prefix

    api.init_app(app)
