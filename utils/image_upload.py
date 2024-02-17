import uuid
from utils import storage


def image_upload(images):
    if images:
        # List to store download URLs
        download_urls = []

        for image_file in images:
            # Generate random image name
            file_extension = image_file.filename.split(".")[-1]
            image_name = f"{uuid.uuid4()}.{file_extension}"

            # Upload image to Firebase storage
            storage.child("images/" + image_name).put(image_file)

            # Get download URL
            download_url = storage.child("images/" + image_name).get_url(None)

            # Append download URL to list
            download_urls.append(download_url)

        return download_urls

    return []
