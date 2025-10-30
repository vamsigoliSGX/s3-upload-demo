import boto3
s3_client=boto3.client('s3')

bucket_name = 'vg-learning-bucket-2025'
object_key  = 'uploads/sample.txt'     
local_path  = 'sample.txt'                  

try:
    s3_client.upload_file(local_path, bucket_name, object_key)
    print('uploaded successfully to bucket')
except Exception as e:
    print('Upload failed')