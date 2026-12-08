locals {
  ecr_repos = toset([
    "freshcart/web",
    "freshcart/api",
    "freshcart/postgres",
    "freshcart/tools",
  ])
}

resource "aws_ecr_repository" "repos" {
  for_each             = local.ecr_repos
  name                 = each.value
  image_tag_mutability = "IMMUTABLE"
  force_delete         = true

  image_scanning_configuration {
    scan_on_push = true
  }

  tags = {
    Project   = "freshcart"
    ManagedBy = "terraform"
  }
}

resource "aws_ecr_lifecycle_policy" "keep_last_5" {
  for_each   = aws_ecr_repository.repos
  repository = each.value.name

  policy = jsonencode({
    rules = [
      {
        rulePriority = 1
        description  = "Keep only the last 5 images"
        selection = {
          tagStatus   = "any"
          countType   = "imageCountMoreThan"
          countNumber = 5
        }
        action = {
          type = "expire"
        }
      }
    ]
  })
}
