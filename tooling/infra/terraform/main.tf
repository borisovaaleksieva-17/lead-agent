##########################################################################
# Sercice Account for Cloud Function
##########################################################################
resource "google_service_account" "service-account" {
    account_id   = "${var.name}-sa-${var.env}"
    display_name = "${var.name} service account"
    project      = var.project_id
}

##########################################################################
# IAM roles for the service account
##########################################################################
resource "google_project_iam_member" "service-account-roles" {
  for_each = toset(var.service_account_roles)
  project  = var.project_id
  role     = each.value
  member   = "serviceAccount:${google_service_account.service-account.email}"
}

##########################################################################
# IAP Invoker Role Binding
##########################################################################
data "google_project" "current" {
  project_id = var.project_id
}

resource "google_cloud_run_service_iam_member" "iap_invoker" {
  location = var.location
  project  = var.project_id
  service  = google_cloud_run_v2_service.default.name
  role     = "roles/run.invoker"
  member   = "serviceAccount:service-${data.google_project.current.number}@gcp-sa-iap.iam.gserviceaccount.com"
}

##########################################################################
# IAM roles for cross-project service accounts
##########################################################################
resource "google_project_iam_member" "cross-project-iam-bindings" {
  for_each = {
    for binding in flatten([
      for project, roles in lookup(var.cross_project_service_account_roles, var.env, {}) : [
        for role in roles : (
          !can(regex("admin", role)) && role != "roles/owner" && role != "roles/editor"
        ) ? {
          project = project
          role       = role
        } : null
      ]
    ]) : "${binding.project}-${binding.role}" => binding
    if binding != null
  }

  project = each.value.project
  role    = each.value.role
  member  = "serviceAccount:${var.name}-sa-${var.env}@${var.project_id}.iam.gserviceaccount.com"
}

##########################################################################
# Cloud Function Configuration
##########################################################################
resource "google_cloud_run_v2_service" "default" {
  provider             = google-beta  
  name                 = "${var.name}-${var.env}"
  project              = var.project_id
  location             = var.location
  ingress              = "INGRESS_TRAFFIC_ALL"
  iap_enabled          = true
  launch_stage         = "BETA"
  deletion_protection  = true
  template {
    service_account = google_service_account.service-account.email
  containers {
      name  = "${var.name}-${var.env}"
      image      = "${var.docker_repository}:${var.docker_tag}"
      ports {
        container_port = 8080
      }
      resources {
        limits = {
          cpu    = var.cpu_limit
          memory = var.available_memory
        }
      }
      env {
        name  = "GOOGLE_GENAI_USE_VERTEXAI"
        value = "1"
      }
      env {
        name  = "GOOGLE_CLOUD_PROJECT"
        value = var.project_id
      }
      env {
        name  = "GOOGLE_CLOUD_LOCATION"
        value = var.location
      }
      env {
        name  = "SELENIUM_SHM_SIZE"
        value = "2g"
      }
    }
  }
}

###########################################################################
# Identity-Aware Proxy (IAP) Configuration
###########################################################################
data "google_iam_policy" "admin" {
  binding {
    role = "roles/iap.httpsResourceAccessor"
    members = [
      "domain:${var.iap_allowed_domain}",
    ]
  }
}

resource "google_iap_web_cloud_run_service_iam_policy" "policy" {
  project = var.project_id
  location = var.location
  cloud_run_service_name = google_cloud_run_v2_service.default.name
  policy_data = data.google_iam_policy.admin.policy_data
}

###########################################################################
# Link existing domain to Cloud Run service
###########################################################################
resource "google_cloud_run_domain_mapping" "default" {
  project  = var.project_id
  location = google_cloud_run_v2_service.default.location
  name     = var.service_domain

  metadata {
    namespace = var.project_id
  }

  spec {
    route_name = google_cloud_run_v2_service.default.name
  }
}
