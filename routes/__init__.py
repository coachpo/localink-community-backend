from flask_restful import Api

from .auth_routes import SignUpResource, LoginResource
from .event_routes import EventResource, EventsResource
from .item_routes import ItemResource, ItemsResource
from .community_channel_routes import CommunityChannelResource, CommunityChannelsResource
from .location_routes import LocationResource

api = Api()

api.add_resource(SignUpResource, '/users/signup')
api.add_resource(LoginResource, '/users/login')
api.add_resource(LocationResource, '/users/location')
api.add_resource(ItemsResource, '/items')
api.add_resource(ItemResource, '/items/<item_id>')
api.add_resource(CommunityChannelsResource, '/community/channels')
api.add_resource(CommunityChannelResource, '/community/channels/<channel_id>')
api.add_resource(EventsResource, '/events')
api.add_resource(EventResource, '/events/<event_id>')
# api.add_resource(ItemsResource, '/notifications')


def initialize_routes(app, url_prefix=None):
    if url_prefix:
        api.prefix = url_prefix

    api.init_app(app)
