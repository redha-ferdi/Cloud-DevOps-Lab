terraform {
  required_version = ">= 1.5, < 2.0"
}

variable "environment" {
  type        = string
  description = "Environment label for the local demo."
  default     = "lab"

  validation {
    condition     = contains(["lab", "dev", "test"], var.environment)
    error_message = "Choose lab, dev or test."
  }
}

locals {
  subnets = {
    application = "10.40.10.0/24"
    management  = "10.40.20.0/24"
  }
}

resource "terraform_data" "design" {
  input = {
    environment = var.environment
    subnets     = local.subnets
  }
}

output "network_design" {
  value = terraform_data.design.output
}
