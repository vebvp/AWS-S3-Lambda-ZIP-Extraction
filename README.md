<div align="center">

# 🚀 AWS Serverless ZIP File Extraction

### Automated ZIP Extraction using Amazon S3, AWS Lambda & Amazon SNS

<p>
  <img src="https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws" />
  <img src="https://img.shields.io/badge/AWS%20Lambda-Python%203.12-orange?logo=awslambda" />
  <img src="https://img.shields.io/badge/Amazon%20S3-Storage-green?logo=amazons3" />
  <img src="https://img.shields.io/badge/Amazon%20SNS-Notifications-red" />
  <img src="https://img.shields.io/badge/Region-ap--south--1-blue" />
</p>

**A serverless AWS automation project that extracts ZIP files automatically when uploaded to Amazon S3 and sends email notifications using Amazon SNS.**

</div>

---

## 📌 Project Overview

This project demonstrates an automated serverless ZIP extraction system built using AWS services.

When a user uploads a ZIP file to the input S3 bucket, an S3 event automatically triggers an AWS Lambda function.

Lambda downloads the ZIP file, extracts its contents using Python, and uploads the extracted files into a separate S3 output bucket.

After successful extraction, Amazon SNS sends a customized email notification containing extraction details and the names of extracted files.

AWS CloudWatch is used to monitor Lambda executions and troubleshoot errors.

## 🏗️ Architecture Diagram

<div align="center">

![AWS Serverless ZIP Extraction Architecture](architecture/architecture.png)

</div>

## ⚙️ How It Works

1. **Upload ZIP:** User uploads a ZIP file to the input S3 bucket.
2. **S3 Event:** Amazon S3 detects the new object and triggers Lambda.
3. **Lambda Execution:** Lambda downloads the ZIP file.
4. **Extraction:** Python's `zipfile` library extracts the files.
5. **S3 Storage:** Extracted files are uploaded to the output S3 bucket.
6. **SNS Notification:** Amazon SNS sends a customized success email containing the extracted file names.
7. **CloudWatch Monitoring:** Lambda execution logs are stored in CloudWatch.

## ☁️ AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Stores uploaded ZIP files and extracted contents |
| AWS Lambda | Executes automated ZIP extraction |
| Amazon SNS | Sends email notifications |
| Amazon CloudWatch | Stores execution logs and monitors Lambda |
| AWS IAM | Manages Lambda permissions |

## 🔧 Project Configuration

| Configuration | Value |
|---|---|
| AWS Region | Asia Pacific (Mumbai) |
| Region Code | `ap-south-1` |
| Input Bucket | `vaibhav-zip-files` |
| Output Bucket | `vaibhav-unzip-files` |
| Lambda Function | `zip-unzip-function` |
| Runtime | Python 3.12 |
| SNS Topic | `TestTopic` |
| S3 Event | `s3:ObjectCreated:*` |
| S3 Suffix Filter | `.zip` |

## 🔔 SNS Email Notification

Amazon SNS sends a customized email after successful ZIP extraction.

The notification includes:

- ZIP file name
- Input S3 bucket
- ZIP file size
- Total extracted files
- Individual extracted file names
- Output S3 bucket
- Lambda function name
- Request ID
- AWS Region
- Execution date and time

A Lambda asynchronous failure destination is also configured to send failure records to SNS.

## 🔐 IAM Permissions

The Lambda execution role is:

`LambdaZipExtractorRole`

The role provides permissions required for:

- Reading ZIP objects from the input S3 bucket.
- Uploading extracted objects to the output S3 bucket.
- Publishing notifications to Amazon SNS.
- Writing execution logs to CloudWatch.

## 📸 Project Screenshots

### 1. Amazon S3 – Input Bucket

![Input S3 Bucket](screenshots/input-bucket.png)

### 2. AWS Lambda – S3 Trigger

![Lambda Trigger](screenshots/lambda-trigger.png)

### 3. Amazon S3 – Output Bucket

![Output S3 Bucket](screenshots/output-bucket.png)

### 4. Amazon SNS – Email Notification

![SNS Email Notification](screenshots/sns-email.png)

### 5. Amazon CloudWatch – Execution Logs

![CloudWatch Logs](screenshots/cloudwatch-logs.png)

### 6. AWS IAM – Execution Role

![IAM Execution Role](screenshots/iam-role.png)

## 💻 Lambda Implementation

The Lambda function is developed using Python 3.12.

### Python Libraries

| Library | Usage |
|---|---|
| `boto3` | AWS service interaction |
| `zipfile` | ZIP file extraction |
| `io` | In-memory ZIP processing |
| `urllib.parse` | Decode S3 object keys |
| `datetime` | Date and time formatting |
| `zoneinfo` | Indian Standard Time |

### Source Code

The complete Lambda implementation is available here:

[`lambda/lambda_function.py`](lambda/lambda_function.py)

## 📂 Repository Structure

```text
AWS-S3-Lambda-ZIP-Extraction/
│
├── architecture/
│   └── architecture.png
│
├── lambda/
│   └── lambda_function.py
│
├── screenshots/
│   ├── input-bucket.png
│   ├── lambda-trigger.png
│   ├── output-bucket.png
│   ├── sns-email.png
│   ├── cloudwatch-logs.png
│   └── iam-role.png
│
├── docs/
│
└── README.md
```

## 🎯 Key Learning Outcomes

Through this practical, I learned:

- How to configure S3 event notifications.
- How to trigger Lambda automatically using S3 events.
- How to process ZIP files using Python.
- How to interact with multiple S3 buckets using Boto3.
- How to configure IAM execution roles and permissions.
- How to integrate Lambda with Amazon SNS.
- How to configure Lambda asynchronous failure destinations.
- How to monitor Lambda executions using CloudWatch.


## 🚀 Deployment Instructions

Follow these steps to recreate this project in your AWS account.

### Step 1: Create S3 Buckets
- Create an input bucket to store uploaded ZIP files.
- Create a separate output bucket to store extracted files.
- Use the same AWS Region for both buckets.

### Step 2: Create IAM Execution Role
- Create an IAM role for AWS Lambda.
- Attach permissions for reading objects from the input bucket.
- Allow uploading objects to the output bucket.
- Allow publishing messages to the SNS topic.
- Allow writing logs to CloudWatch.

### Step 3: Create SNS Topic
- Create an Amazon SNS Standard topic.
- Subscribe your email address.
- Confirm the email subscription.

### Step 4: Create Lambda Function
- Create a Lambda function using Python 3.12.
- Select the IAM execution role created earlier.
- Add the ZIP extraction Python code.
- Configure the SNS topic ARN in the code.

### Step 5: Configure S3 Trigger
- Add an S3 trigger to the Lambda function.
- Select the input bucket.
- Event type: `s3:ObjectCreated:*`
- Suffix: `.zip`

### Step 6: Configure Failure Destination
- Open Lambda asynchronous invocation settings.
- Configure the SNS topic as the On failure destination.

### Step 7: Test the Project
- Upload a ZIP file to the input bucket.
- Check Lambda execution in CloudWatch.
- Verify extracted files in the output bucket.
- Check your email for the SNS success notification.

## 👨‍💻 Author

**Vaibhav Patil**

BCA Graduate | AWS & DevOps Learner

- GitHub: [@vebvp](https://github.com/vebvp)
- Project Repository: [AWS-S3-Lambda-ZIP-Extraction](https://github.com/vebvp/AWS-S3-Lambda-ZIP-Extraction)

---

<div align="center">

### ⭐ If you find this project useful, consider giving it a star!

**Built as part of my hands-on AWS Cloud learning journey.**
