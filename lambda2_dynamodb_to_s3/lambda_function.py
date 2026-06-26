import json
import boto3


s3 = boto3.client("s3")


bucket = "weather-data-lake-ajith"


def lambda_handler(event, context):

    for record in event["Records"]:

        if record["eventName"] == "INSERT":

            data = record["dynamodb"]["NewImage"]

            weather = {

                "city":
                data["city"]["S"],

                "temperature":
                float(data["temperature"]["N"]),

                "humidity":
                float(data["humidity"]["N"]),

                "weather":
                data["weather"]["S"]

            }


            s3.put_object(

                Bucket=bucket,

                Key=f"raw/weather/{weather['city']}.json",

                Body=json.dumps(weather)

            )


    return {
        "statusCode":200
    }