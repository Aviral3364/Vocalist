provider "google" {
  project = var.project_id
  region  = var.region
}

# --- Pub/Sub ---
resource "google_pubsub_topic" "ingestion_topic" {
  name = "vocalist-ingestion"
}

resource "google_pubsub_subscription" "worker_push_subscription" {
  name  = "vocalist-worker-push"
  topic = google_pubsub_topic.ingestion_topic.name

  push_config {
    # The URL of the worker Cloud Run service
    push_endpoint = "${google_cloud_run_v2_service.worker.uri}/pubsub/push"
  }
}

# --- Cloud Run: API Gateway ---
resource "google_cloud_run_v2_service" "api" {
  name     = "vocalist-api"
  location = var.region

  template {
    containers {
      image = "gcr.io/${var.project_id}/vocalist-api:latest"
      
      env {
        name  = "PROJECT_ID"
        value = var.project_id
      }
      env {
        name  = "INGESTION_TOPIC"
        value = google_pubsub_topic.ingestion_topic.name
      }
    }
  }
}

# --- Cloud Run: Worker ---
resource "google_cloud_run_v2_service" "worker" {
  name     = "vocalist-worker"
  location = var.region

  template {
    containers {
      image = "gcr.io/${var.project_id}/vocalist-worker:latest"
      
      env {
        name  = "PROJECT_ID"
        value = var.project_id
      }
    }
  }
}

# --- Firestore (Native Mode) ---
resource "google_firestore_database" "database" {
  project     = var.project_id
  name        = "(default)"
  location_id = var.region
  type        = "FIRESTORE_NATIVE"
}

# --- Secret Manager ---
resource "google_secret_manager_secret" "linkedin_token" {
  secret_id = "linkedin_token_default"
  
  replication {
    auto {}
  }
}
