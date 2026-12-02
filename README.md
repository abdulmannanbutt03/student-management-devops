# Student Management System: DevOps Pipeline

A Flask + PostgreSQL student management app (Add, View, Update, Delete) with an automated DevOps workflow.

## Tools
Git/GitHub, GitHub Actions, pytest, Docker, Docker Compose, Terraform (Docker provider), Ansible.

## Structure
- `app.py`, `templates/`: application
- `tests/test_app.py`: 4 pytest test cases
- `.github/workflows/ci.yml`: CI (checkout, build, test)
- `Dockerfile`, `docker-compose.yml`: containerization and deployment
- `terraform/`: network, volume, image and container (local Docker)
- `ansible/`: inventory and playbook

## Run the app
```bash
docker compose up -d --build
```
Open http://localhost:5000

## Run tests
```bash
pip install -r requirements.txt
python -m pytest -v
```

## Terraform
```bash
cd terraform
terraform init && terraform validate && terraform plan
terraform apply && terraform output
terraform destroy
```

## Ansible
```bash
cd ansible
ansible-playbook -i inventory.ini playbook.yml --ask-become-pass
```

## Branching
`main` (stable), `development` (integration), `feature/*` (merged via `--no-ff`).

## Note
AI assistance was used while preparing this assignment.