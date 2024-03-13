from flask_restful import Api

from .ad_routes import AdResource, AdsResource
from .community_channel_routes import CommunityChannelResource, CommunityChannelsResource, JoiningRequestResource, \
    JoiningRequestsResource
from .community_chat_routes import CommunityChatResource, CommunityChatMessageResource
from .event_routes import EventResource, EventsResource
from .item_routes import ItemResource, ItemsResource
from .location_routes import LocationResource
from .notification_routes import NotificationResource, NotificationsResource
from .private_chat_routes import PrivateChatsResource, PrivateChatMessageResource
from .user_routes import LogoutResource, SignUpResource, LoginResource, DashboardResource, UserResource

api = Api()

api.add_resource(SignUpResource, '/users/signup')
api.add_resource(LoginResource, '/users/login')
api.add_resource(LogoutResource, '/users/logout')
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

# community chat
# join the community chat
api.add_resource(CommunityChatResource, '/chats/community/<community_id>')
# send and receive community chat messages
# load latest 20 messages by default
api.add_resource(CommunityChatMessageResource, '/chats/community/<community_id>/messages')
# User private chat list
# User private chat get all chats, create and dismiss
api.add_resource(PrivateChatsResource, '/chats/private')
# User private chat messages, send and receive
# load latest 20 messages by default
api.add_resource(PrivateChatMessageResource, '/chats/private/<chat_id>/messages')


def initialize_routes(app, url_prefix=None):
    if url_prefix:
        api.prefix = url_prefix

    api.init_app(app)
