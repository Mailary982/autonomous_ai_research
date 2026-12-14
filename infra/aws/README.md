# AWS Deployment Architecture & Guide

## Logical Topology
Internet -> HTTPS ALB (ACM TLS) -> ECS Fargate (`api` + background workers) -> RDS PostgreSQL 16 (`pgvector`) + ElastiCache Redis + S3 Artifact Bucket.

## Security Boundaries
1. **IAM Least Privilege**: ECS Task Role only has scoped `s3:GetObject`, `s3:PutObject`, `s3:ListBucket` on the dedicated artifacts bucket.
2. **Secrets Externalization**: API keys, DB credentials, and LLM keys live in AWS Secrets Manager (`autonomous-ai-research/<env>/app`), never in source control or container images.
3. **Private Subnets**: RDS PostgreSQL and ElastiCache Redis sit in private subnets accessible only from ECS security groups.
4. **HTTPS Termination**: ALB enforces TLS 1.2+ with `/health/ready` target group health checks.

## Deployment Sequence
1. Run local test & evaluation suite (`pytest` and `python scripts/run_evaluation.py`).
2. Build and push container image to Amazon ECR.
3. Apply Terraform (`terraform init && terraform apply`).
4. Run `alembic upgrade head` via one-off ECS task or container entrypoint.
5. Verify `/health/live`, `/health/ready`, `/metrics`, and run smoke benchmark.
