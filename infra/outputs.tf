output "api_service_url" {
  description = "The URL of the Vocalist API Gateway deployed on Cloud Run."
  value       = google_cloud_run_v2_service.api.uri
}

output "worker_service_url" {
  description = "The URL of the Vocalist async worker deployed on Cloud Run."
  value       = google_cloud_run_v2_service.worker.uri
}

output "pubsub_topic_name" {
  description = "The Pub/Sub topic used to trigger the ingestion worker."
  value       = google_pubsub_topic.ingestion_topic.name
}
