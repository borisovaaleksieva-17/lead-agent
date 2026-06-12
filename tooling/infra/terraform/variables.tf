variable "name" {
  description = "Cloud Function name"
  type        = string
  default     = "leads-agent"
}

variable "location" {
  description = "Deployment region"
  type        = string
  default     = "us-central1"
}

variable "project_id" {
  description = "GCP project ID"
  type        = string
  default     = "your-gcp-project-id"
}

variable "env" {
  description = "Deployment environment (e.g., dev, prod)"
  type        = string
  default     = "dev"
}
variable "description" {
  description = "Function description"
  type        = string
  default     = "Leads Agent Cloud Function"
}

variable "docker_repository" {
  description = "Full path to the Docker image repository"
  type        = string
  default     = "us.gcr.io/your-gcp-project-id/leads-agent"

}

variable "docker_tag" {
  description = "Docker image tag to use"
  type        = string
}

variable "entry_point" {
  description = "Function entry point (defined in Dockerfile)"
  type        = string
  default     = "main"
}

variable "max_instance_count" {
  description = "Maximum number of instances"
  type        = number
  default     = 3
}

variable "min_instance_count" {
  description = "Minimum number of instances"
  type        = number
  default     = 0
}

variable "timeout_seconds" {
  description = "Function timeout in seconds"
  type        = number
  default     = 60
}

variable "available_memory" {
  description = "Available memory for the function"
  type        = string
  default     = "4Gi"
}

variable "cpu_limit" {
  description = "CPU limit for the function"
  type        = string
  default     = "4"
}

variable "service_account_roles" {
  description = "IAM roles for the service account"
  type        = list(string)
  default     = [
    "roles/logging.logWriter",
    "roles/cloudtrace.agent",
    "roles/secretmanager.secretAccessor",
    "roles/run.invoker",
    "roles/cloudfunctions.invoker",
    "roles/aiplatform.user"
  ]
}

variable "runtime" {
  description = "Function runtime"
  type        = string
  default     = "python311"
}

variable "iap_allowed_domain" {
  description = "Google Workspace domain allowed to access the service through IAP"
  type        = string
  default     = "example.com"
}

variable "service_domain" {
  description = "Custom domain mapped to the Cloud Run service"
  type        = string
  default     = "leads-agent.example.com"
}

variable "cross_project_service_account_roles" {
  description = "Cross-project service account roles"
  type        = map(map(list(string)))
  default     = {}
}
