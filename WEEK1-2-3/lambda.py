import json

def lambda_handler(event, contexet):
    if event['httpMethod'] == 'POST':
        body = json.loads(event['body'])


        response = {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Data received successfully!',
                'receieved_data': body
            })
        }
    else:
        response = {
            'statusCode': 400,
            'body': json.dumps({
                'message': 'Only POST requests are supported.'
            })
        }