output "container_name" {
  description = "Name of the running container"
  value       = docker_container.web.name
}

output "network_name" {
  description = "Name of the Docker network"
  value       = docker_network.app_network.name
}

output "access_url" {
  description = "URL to access the container"
  value       = "http://localhost:${var.external_port}"
}