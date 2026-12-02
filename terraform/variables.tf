variable "network_name" {
  description = "Name of the Docker network"
  type        = string
  default     = "student-tf-network"
}

variable "volume_name" {
  description = "Name of the Docker volume"
  type        = string
  default     = "student-tf-volume"
}

variable "image_name" {
  description = "Docker image to run"
  type        = string
  default     = "nginx:alpine"
}

variable "container_name" {
  description = "Name of the container"
  type        = string
  default     = "student-tf-web"
}

variable "external_port" {
  description = "Host port mapped to the container"
  type        = number
  default     = 8081
}