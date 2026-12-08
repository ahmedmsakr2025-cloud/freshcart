terraform {
  backend "s3" {
    bucket       = "freshcart-tfstate-675088681782"
    key          = "freshcart/eks/terraform.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true
  }
}
