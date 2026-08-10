variable "project_id" {
  type        = string
  description = "The Google Cloud Project ID where Vocalist will be deployed."
}

variable "region" {
  type        = string
  description = "The GCP region for the Cloud Run services and databases."
  default     = "us-central1"
}
