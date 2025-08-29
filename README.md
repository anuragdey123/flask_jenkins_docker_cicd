# Flask + Jenkins + Docker CI/CD Pipeline

This project demonstrates a complete CI/CD pipeline for a Flask application using Jenkins and Docker. The pipeline automates the testing, building, and deployment of the Flask application.

## Project Structure

```
.
├── app.py                # Flask application
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration for Flask app
├── Jenkinsfile          # Jenkins pipeline definition
├── docker-compose.yml   # Jenkins setup with Docker
└── tests/
    └── test_app.py      # Test cases for the Flask app
```

## Prerequisites

- Docker
- Docker Compose
- Git

## Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd flask_jenkins_docker_cicd
```

### 2. Start Jenkins

```bash
docker-compose up -d
```

### 3. Access Jenkins

1. Open your browser and go to [http://localhost:8080](http://localhost:8080)
2. Get the initial admin password:
   ```bash
   docker exec -it jenkins cat /var/jenkins_home/secrets/initialAdminPassword
   ```
3. Install suggested plugins
4. Create an admin user or continue with the default admin account

### 4. Install Required Jenkins Plugins

- Docker Pipeline
- Credentials Plugin
- Git Plugin

### 5. Set Up Docker Hub Credentials (Optional)

If you want to push the Docker image to Docker Hub:

1. Go to Jenkins Dashboard > Manage Jenkins > Manage Credentials
2. Add new credentials with ID `dockerhub` (username + password)

## Running the Pipeline

1. Create a new Pipeline job in Jenkins
2. Select "Pipeline script from SCM"
3. Choose Git and enter the repository URL
4. Save and run the pipeline

## Pipeline Stages

The Jenkins pipeline consists of the following stages:

1. **Checkout**: Fetches the source code from the repository
2. **Test**: Installs dependencies and runs tests
3. **Build**: Builds the Docker image
4. **Deploy**: Stops any running containers and starts a new one

## Testing Locally

### Run Tests

```bash
pip install -r requirements.txt
python -m pytest tests/ -v
```

### Run the Application

```bash
python app.py
```

Access the application at [http://localhost:5000](http://localhost:5000)

### Build and Run with Docker

```bash
# Build the image
docker build -t flask-jenkins-app .

# Run the container
docker run -d -p 5000:5000 --name flask-app flask-jenkins-app
```

## API Endpoints

- `GET /`: Returns a welcome message and environment information
- `GET /health`: Health check endpoint

## Security Notes

- This setup mounts the host Docker socket into Jenkins for simplicity. In production, consider using Docker-in-Docker or another secure method.
- The Jenkins instance uses default credentials (admin/password). Change these in production.

## Troubleshooting

- If Jenkins can't access Docker, ensure the Docker socket is properly mounted
- Check Jenkins logs for errors: `docker logs jenkins`
- Make sure all required ports (8080, 50000) are available

## License

MIT
