import boto3
import time
import uuid

from pprint import pprint

AWS_REGION = "us-east-1"
AMI_ID = "ami-068c0051b15cdb816"
INSTANCE_TYPE = "t2.micro"
KEY_PAIR_NAME = "KeyPairForWindowsMachine"

ec2_client = boto3.client('ec2', region_name=AWS_REGION)

def create_ec2_instance():
    """ Launch a new EC2 Instance """
    new_guid = uuid.uuid4()

    try:
        response = ec2_client.run_instances(
            ImageId = AMI_ID,
            InstanceType = INSTANCE_TYPE,
            MinCount = 1,
            MaxCount = 1,
            KeyName = KEY_PAIR_NAME,
            TagSpecifications = [
                {
                    'ResourceType': 'instance',
                    'Tags': [
                        {
                            'Key': 'Name',
                            'Value': new_guid.hex
                        }
                    ]
                }
            ]
        )

        instance_id = response["Instances"][0]["InstanceId"]
        print(f"Successfully created instance with ID: {instance_id}")
        return instance_id

    except Exception as e:
        print (f"Error Creating Instance: {e}")
        return None
    
if __name__ == "__main__":
    instances = []
    # for count in range(5):
    instance_id = create_ec2_instance()
    if instance_id != None:
        instances.append(instance_id)

    print (instances)
    # while (True):
    time.sleep(30)

    try:
        response = ec2_client.describe_instances(InstanceIds=instances)
        reservations = response['Reservations']
        for reservation in reservations:
            instances_from_reservation = reservation["Instances"]
            for instance in instances_from_reservation:
                pprint ('----')
                pprint (f'Instance:  {instance["InstanceId"]}, State:  {instance["State"]}')
                pprint (instance)
                pprint ("----")
            # instances_from_response = response['Reservations'][0]['Instances']

            # for instance_info in instances_from_response:
            #     print(f"Instance Public DNS Name: {instance_info['PublicDnsName']}: State={instance_info['State']['Name']}")
    except Exception as ex:
        print (f"Exception occurred: {ex}")

    # print ("Desctroying all instances")
    # response = ex2_client.terminate_instances (
    #     InstanceIds = instances,
    #     Force = True
    # )

