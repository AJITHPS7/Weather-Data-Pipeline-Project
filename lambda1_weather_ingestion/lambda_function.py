import json
import urllib.request
import urllib.parse
import boto3
from decimal import Decimal

table = boto3.resource(
    "dynamodb"
).Table("weather_data")

API_KEY = "e3ba0ddbec6116aa01d01725e0af4d9e"


def lambda_handler(event, context):
    city = "Munnar"
    API_KEY = "e3ba0ddbec6116aa01d01725e0af4d9e"

    params = urllib.parse.urlencode(
        {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
    )

    url = (
            "https://api.openweathermap.org/data/2.5/weather?"
            + params
    )

    response = urllib.request.urlopen(url)

    data = json.loads(
        response.read()
    )

    item = {

        "city": data["name"],

        "temperature": Decimal(
            str(data["main"]["temp"])
        ),

        "humidity": Decimal(
            str(data["main"]["humidity"])
        ),

        "weather": data["weather"][0]["main"]

    }

    # Save to DynamoDB
    # table.put_item(
    #     Item=item
    # )

    result = table.put_item(
        Item=item
    )

    print("DynamoDB response:")
    print(result)

    # Return response
    return {

        "statusCode": 200,

        "body": json.dumps(
            item,
            default=float
        )

    }
