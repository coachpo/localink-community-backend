import geohash2
from geopy.distance import geodesic

def distance_between_geohashes(geo_hash1, geo_hash2):
    # Decode geohashes to latitude and longitude coordinates
    lat1, lon1 = geohash2.decode(geo_hash1)
    lat2, lon2 = geohash2.decode(geo_hash2)

    # Calculate distance using Haversine formula
    distance = geodesic((lat1, lon1), (lat2, lon2)).kilometers
    
    return distance

def is_within_range(geohash1, geohash2, threshold_km=2):
    # Calculate distance between geohashes
    distance = distance_between_geohashes(geohash1, geohash2)
    print(distance)
    # Check if distance is within threshold
    return distance <= threshold_km