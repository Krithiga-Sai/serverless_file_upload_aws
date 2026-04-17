Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> import json
... import boto3
... 
... dynamodb = boto3.resource('dynamodb')
... table = dynamodb.Table('FileUploads')
... 
... def lambda_handler(event, context):
... 
...     #If API Gateway triggered
...     if "requestContext" in event:
...         response = table.scan()
...         return {
...             'statusCode': 200,
...             'body': json.dumps(response.get('Items', []))
...         }
... 
...     #If S3 triggered
...     elif "Records" in event:
...         for record in event['Records']:
...             file_name = record['s3']['object']['key']
...             
...             table.put_item(
...                 Item={
...                     'fileName': file_name
...                 }
...             )
... 
...         return {
...             'statusCode': 200,
...             'body': json.dumps('Stored in DB')
...         }
... 
...     #fallback (prevents crash)
...     return {
...         'statusCode': 200,
...         'body': json.dumps('No valid trigger')
