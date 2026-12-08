output "ecr_repository_urls" {
  description = "Private ECR repository URLs"
  value       = { for k, v in aws_ecr_repository.repos : k => v.repository_url }
}
