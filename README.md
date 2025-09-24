# DevOps Task 2 – Jenkins CI/CD Pipeline

## Objective
Automate build, test, and deploy using Jenkins + Docker.

## Project Structure
```
jenkins_task2_project/
│── Jenkinsfile
│── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│── README.md
```

## Steps
1. Installed Jenkins (via Docker).
2. Created Jenkinsfile with `build`, `test`, `deploy` stages.
3. Configured Jenkins pipeline to trigger on GitHub commits.
4. Tested the pipeline successfully.

## Run Locally
```bash
docker build -t myapp ./app
docker run -p 8080:8080 myapp
```
