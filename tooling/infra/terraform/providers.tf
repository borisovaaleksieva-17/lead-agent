#
# Usage:
# Configure deployment values in terraform.tfvars or via environment variables:
#
#   export TF_VAR_project_id="your-gcp-project-id"
#   export TF_VAR_env="dev"
#   terraform init -backend-config="bucket=your-terraform-state-bucket"
#

terraform {
  required_version = ">= 1.6.0"

  backend "gcs" {
    bucket = "your-terraform-state-bucket"
    prefix = "leads-agent/cloud-function"
  }

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "6.46.0"
    }
  }
}
