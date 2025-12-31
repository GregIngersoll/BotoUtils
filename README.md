# BotoUtils

This contains specific AWS-related Python utilities.
Other utilities may exist here as well, just for experimentation.

## Requirements:
- Boto3 version 1.42.18, with the AWS CRT.  Please refer to Boto3 Documentation for more details:  https://boto3.amazonaws.com/v1/documentation/api/latest/index.html


## List of Utilities:

1. s3Directory:  Lists contents of S3 buckets:
    - Usage:  s3Directory <s3bucket> <s3object>
    - No S3 bucket specified:  lists objects of all S3 buckets available.
    - S3 bucket specified:  Lists objects of that S3 bucket.
    - S3 bucket and S3 object:  Lists properties of S3 object.

    Note:  Usage requires s3bucket if s3object specified.

1. s3DirectoryRegular:  Does an ls in a given S3 directory, repeating every X seconds.
1. s3DirectoryWatch:  Does an ls in a given S3 directory, and watches the S3 directory for changes.
1. 
