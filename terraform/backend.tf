terraform {
  backend "s3" {
    bucket         = "freshcart-tfstate-675088681782"
    key            = "freshcart/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "freshcart-tflocks"
    encrypt        = true
    profile        = "contractor"
  }
}
