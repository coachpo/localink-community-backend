from flask_restful import Api

from .auth_routes import SignUpResource, LoginResource
from .location_routes import LocationResource
from .item_routes import ItemResource, ItemsResource

api = Api()

api.add_resource(SignUpResource, '/users/signup')
api.add_resource(LoginResource, '/users/login')
api.add_resource(LocationResource, '/users/location')
api.add_resource(ItemsResource, '/items')
api.add_resource(ItemResource, '/items/<item_id>')

def initialize_routes(app, url_prefix=None):
    if url_prefix:
        api.prefix = url_prefix

    api.init_app(app)
