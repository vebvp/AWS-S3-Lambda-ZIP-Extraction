import boto3
import zipfile
import io
import urllib.parse
from datetime import datetime
from zoneinfo import ZoneInfo

# AWS Clients
s3 = boto3.client('s3')
sns = boto3.client('sns')

# S3 Buckets
INPUT_BUCKET = 'vaibhav-zip-files'
OUTPUT_BUCKET = 'vaibhav-unzip-files'

# SNS Topic
SNS_TOPIC_ARN = 'arn:aws:sns:ap-south-1:************:TestTopic'


def lambda_handler(event, context):

    for record in event['Records']:

        # Get uploaded ZIP details
        source_bucket = record['s3']['bucket']['name']

        file_key = urllib.parse.unquote_plus(
            record['s3']['object']['key']
        )

        file_size = record['s3']['object']['size']

        print(f"Received ZIP file: {file_key}")

        # Download ZIP from S3
        response = s3.get_object(
            Bucket=source_bucket,
            Key=file_key
        )

        zip_content = response['Body'].read()

        # Extract ZIP contents
        extracted_count = 0
        extracted_file_names = []

        with zipfile.ZipFile(io.BytesIO(zip_content)) as zip_file:

            for file in zip_file.infolist():

                if file.is_dir():
                    continue

                # Extract individual file
                extracted_content = zip_file.read(file)

                # Create output path (existing logic)
                output_key = file_key.rsplit('/', 1)[0] + '/' + \
                    file.filename if '/' in file_key else \
                    file_key.replace('.zip', '') + '/' + file.filename

                # Upload extracted file to S3
                s3.put_object(
                    Bucket=OUTPUT_BUCKET,
                    Key=output_key,
                    Body=extracted_content
                )

                extracted_count += 1

                # Store extracted file name
                extracted_file_names.append(file.filename)

                print(f"Uploaded: {output_key}")

        # Current date and time (India)
        current_time = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).strftime("%d %B %Y | %I:%M:%S %p IST")

        # Convert file size
        size_kb = round(file_size / 1024, 2)

        # Generate extracted file list
        file_list = "\n".join(
            f"{i}. {name}"
            for i, name in enumerate(extracted_file_names, start=1)
        )

        # Create professional email
        email_message = f"""
========================================
        AWS ZIP EXTRACTION REPORT
========================================

STATUS: SUCCESSFULLY COMPLETED

ZIP FILE DETAILS
----------------------------------------
File Name       : {file_key}
Input Bucket    : {source_bucket}
File Size       : {size_kb} KB

EXTRACTION DETAILS
----------------------------------------
Extraction      : Completed
Extracted Files : {extracted_count}
Output Bucket   : {OUTPUT_BUCKET}

EXTRACTED FILE NAMES
----------------------------------------
{file_list}

EXECUTION DETAILS
----------------------------------------
Lambda Function : {context.function_name}
Request ID      : {context.aws_request_id}
AWS Region      : ap-south-1
Date & Time     : {current_time}

========================================
Your ZIP file has been successfully
extracted and uploaded to Amazon S3.

        AWS LAMBDA NOTIFICATION
========================================
"""

        # Send custom SNS notification
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="SUCCESS: ZIP Extraction Completed",
            Message=email_message
        )

        print("SNS notification sent successfully!")

    return {
        'statusCode': 200,
        'body': 'ZIP extraction and SNS notification completed!'
    }
