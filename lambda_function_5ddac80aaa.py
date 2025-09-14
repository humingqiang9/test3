import json

def lambda_handler(event, context):
    """
    A simple AWS Lambda function that returns a success message.
    
    Args:
        event (dict): The event data passed to the Lambda function
        context (object): The runtime information of the Lambda function
    
    Returns:
        dict: A response object with statusCode and body
    """
    
    # Create a success response
    response = {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Success! The Lambda function executed successfully.",
            "status": "success"
        })
    }
    
    return response