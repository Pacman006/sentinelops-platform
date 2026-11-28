variable "aws_region" {
  description = "AWS deployment region"
  default     = "ap-south-1"
}

variable "instance_type" {
  description = "AWS Free-Tier eligible EC2 instance type"
  default     = "t3.micro"
}

variable "allowed_cidr" {
  description = "CIDR block permitted for SSH and Kubernetes API access"
  default     = "0.0.0.0/0"
}
