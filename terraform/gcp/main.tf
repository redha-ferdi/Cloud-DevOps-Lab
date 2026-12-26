terraform {
  required_version = ">= 1.5, < 2.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }
}

variable "project_id" {
  type        = string
  description = "Explicitly authorized GCP sandbox project."
}

variable "region" {
  type    = string
  default = "europe-west1"
}

provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_compute_network" "lab" {
  name                    = "rf-devops-lab"
  auto_create_subnetworks = false
  routing_mode            = "REGIONAL"
}

resource "google_compute_subnetwork" "app" {
  name                     = "rf-devops-lab-app"
  region                   = var.region
  ip_cidr_range            = "10.60.10.0/24"
  network                  = google_compute_network.lab.id
  private_ip_google_access = true
}

output "subnet_id" {
  value = google_compute_subnetwork.app.id
}
