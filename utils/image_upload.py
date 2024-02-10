from utils import storage

def image_upload(images):
    if images:
        # List to store download URLs
        download_urls = []
                
        for image_file in images:
            # Upload each image to Firebase Storage
            image_name = image_file.filename
            storage.child("images/" + image_name).put(image_file)
            
            # Get download URL
            download_url = storage.child("images/" + image_name).get_url(None)
                        
            # Append download URL to list
            download_urls.append(download_url)

        return download_urls
    
    return []