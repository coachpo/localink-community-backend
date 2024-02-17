from utils import db, auth

def fetch_dashboard_data():
    # Assuming you have the user_id of the current logged-in user
    user_id = auth.current_user["localId"]

    # Fetch the joined_channels for the current user
    joined_channels = db.child("users").child(user_id).child("joined_channels").get().val()

    # Initialize lists to store the filtered items and events
    filtered_items = []
    filtered_events = []

    # Check if the user has joined any channels
    if joined_channels:
        # Iterate over each channel_id in the joined_channels
        for channel_id in joined_channels:
            # Fetch channel's title from the community_channels node
            channel_name = db.child("community_channels").child(channel_id).get().val()["title"]

            # Fetch items where the channel_id matches the current channel_id
            items = db.child("items").order_by_child("channel_id").equal_to(channel_id).limit_to_last(5).get()
            # Add the fetched items to the filtered_ list
            for item in items.each():
                # Add the channel_name to the item object
                filtered_item = item.val()
                filtered_item["channel_name"] = channel_name
                filtered_items.append(filtered_item)

            # Fetch events where the channel_id matches the current channel_id
            events = db.child("events").order_by_child("channel_id").equal_to(channel_id).limit_to_last(5).get()
            # Add the fetched events to the filtered_events list
            for event in events.each():
                # Add the channel_name to the event object
                filtered_event = event.val()
                filtered_event["channel_name"] = channel_name
                filtered_events.append(filtered_event)

    # Return the filtered items and events in reverse order based on created_at timestamp
    filtered_items = sorted(filtered_items, key=lambda x: x["created_at"], reverse=True)
    filtered_events = sorted(filtered_events, key=lambda x: x["created_at"], reverse=True)

    # Limit the number of items and events to 5
    filtered_items = filtered_items[:5]
    filtered_events = filtered_events[:5]

    return {
        "items": filtered_items,
        "events": filtered_events
    }


    
