#!/bin/bash
# Sample helper script: assumes AWS CLI configured with appropriate profile
echo "Enabling Security Hub (requires AWS CLI access)..."
aws securityhub enable-security-hub --region us-east-1
echo "Subscribing to CIS standard..."
# You may need to supply the correct standards-arn for your region/account
aws securityhub create-standards-subscription --standards-arn arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0
echo "Done. Review the Security Hub console to confirm."
