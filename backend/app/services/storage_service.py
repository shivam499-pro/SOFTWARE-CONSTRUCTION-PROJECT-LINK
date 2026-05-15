import os
from azure.storage.blob import BlobServiceClient
from flask import current_app


def upload_to_storage(file_path: str, blob_name: str) -> str:
    """Upload file to Azure Blob Storage or return local path."""
    
    connection_string = current_app.config.get('AZURE_STORAGE_CONNECTION_STRING')
    
    if connection_string:
        try:
            blob_service = BlobServiceClient.from_connection_string(connection_string)
            container_name = current_app.config.get('AZURE_STORAGE_CONTAINER', 'certificates')
            container_client = blob_service.get_container_client(container_name)
            
            with open(file_path, 'rb') as data:
                container_client.upload_blob(name=blob_name, data=data, overwrite=True)
            
            return f"https://{blob_service.account_name}.blob.core.windows.net/{container_name}/{blob_name}"
        except Exception as e:
            print(f"Azure upload failed: {e}")
    
    # Return local path for development
    return file_path


def download_from_storage(blob_name: str) -> bytes:
    """Download file from Azure Blob Storage."""
    
    connection_string = current_app.config.get('AZURE_STORAGE_CONNECTION_STRING')
    
    if connection_string:
        blob_service = BlobServiceClient.from_connection_string(connection_string)
        container_name = current_app.config.get('AZURE_STORAGE_CONTAINER', 'certificates')
        container_client = blob_service.get_container_client(container_name)
        
        blob_client = container_client.get_blob_client(blob_name)
        return blob_client.download_blob().readall()
    
    return None