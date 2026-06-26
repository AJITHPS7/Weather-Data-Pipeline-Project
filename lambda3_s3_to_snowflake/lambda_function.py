import json
import boto3
import snowflake.connector
from urllib.parse import unquote_plus


s3 = boto3.client("s3")


def lambda_handler(event, context):

    print("Number of messages:", len(event["Records"]))

    for record in event["Records"]:

        try:
            # SQS body contains S3 event JSON
            body = json.loads(record["body"])

            print("SQS Body:")
            print(body)

            # S3 event
            s3_record = body["Records"][0]

            bucket = s3_record["s3"]["bucket"]["name"]

            # Decode + to space
            key = unquote_plus(
                s3_record["s3"]["object"]["key"]
            )

            print("Bucket:", bucket)
            print("Original Key:",
                  s3_record["s3"]["object"]["key"])
            print("Decoded Key:", key)


            # Get file from S3
            response = s3.get_object(
                Bucket=bucket,
                Key=key
            )

            data = response["Body"].read().decode("utf-8")

            print("Weather Data:")
            print(data)


            weather = json.loads(data)


            # Snowflake connection
            conn = snowflake.connector.connect(
                user="lambda_user",
                password="PASSWORD",
                account="LKZVCUA-HG48949",
                warehouse="COMPUTE_WH",
                database="WEATHER_DB",
                schema="WEATHER_SCHEMA",
                role="PUBLIC"
            )


            cursor = conn.cursor()


            cursor.execute(
                """
                INSERT INTO WEATHER_DATA
                (
                    CITY,
                    TEMPERATURE,
                    HUMIDITY,
                    WEATHER
                )
                VALUES (%s,%s,%s,%s)
                """,
                (
                    weather["city"],
                    weather["temperature"],
                    weather["humidity"],
                    weather["weather"]
                )
            )


            conn.commit()


            cursor.close()
            conn.close()


            print("Inserted successfully")


        except Exception as e:
            print("ERROR:", str(e))


    return {
        "statusCode": 200,
        "body": "Processed successfully"
    }