/*
Terraform example (high-level). Customize provider credentials and region.
This is NOT production-ready — review and adapt before applying.
*/
provider "aws" {
  region = "us-east-1"
}

# Enable Security Hub
resource "aws_securityhub_account" "example" {}

# Enable CIS AWS Foundations standard
resource "aws_securityhub_standards_subscription" "cis" {
  standards_arn = "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0"
}
