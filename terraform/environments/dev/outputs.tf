output "ec2_public_ip" {
  value = aws_instance.k3s_node.public_ip
}

output "ecr_repository_url" {
  value = aws_ecr_repository.app.repository_url
}

output "secrets_manager_arn" {
  value = aws_secretsmanager_secret.db_secret.arn
}
