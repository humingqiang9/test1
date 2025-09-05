import json
import random
import string

def lambda_handler(event, context):
    # Generate a random success message
    random_string = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
    message = f"Success! Random identifier: {random_string}"
    
    # Return a proper Lambda response
    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': message,
            'status': 'success'
        })
    }