"""Example AWS Lambda to perform automated remediation for a Security Hub finding.

This is a sample and must be adapted to your account, IAM roles, and the exact findings you want to remediate.
Requires: boto3
"""
import json
import boto3
import os

securityhub = boto3.client('securityhub')
ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    # This sample assumes the Lambda is triggered with a Security Hub finding as input.
    print("Received event:", json.dumps(event))
    finding = event.get('detail', {}).get('findings', [None])[0]
    if not finding:
        return {"status": "no-finding"}

    resources = finding.get('Resources', [])
    for r in resources:
        if r.get('Type') == 'AwsEc2Instance':
            instance_id = r.get('Id').split('/')[-1]
            print("Attempting to remediate EC2 instance:", instance_id)
            try:
                # Example remediation: stop instance (careful in prod)
                ec2.stop_instances(InstanceIds=[instance_id])
                print("Stopped instance", instance_id)
            except Exception as e:
                print("Remediation error:", e)

    # Optionally, update finding workflow status
    try:
        securityhub.batch_update_findings(
            FindingIdentifiers=[{
                'Id': finding['Id'],
                'ProductArn': finding['ProductArn']
            }],
            Note={'Text': 'Automated remediation attempted', 'UpdatedBy': 'remediation-lambda'},
            Workflow={'Status': 'NOTIFIED'}
        )
    except Exception as e:
        print("Failed to update finding:", e)

    return {"status": "remediation-attempted"}
