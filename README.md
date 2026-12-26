# Love Calculator – Docker Assignment

## Project Overview

Love Calculator is a simple Flask web application that calculates a compatibility percentage between two names and stores the calculation history in a PostgreSQL database.

This project demonstrates the practical use of Docker, Docker images, containers, volumes, networking, and Docker Compose to containerise and manage a multi-container application.

## Technologies Used

- Python 3.11
- Flask
- Flask-SQLAlchemy
- PostgreSQL 16
- Docker
- Docker Compose

## Project Structure

```text
love-calculator/
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── README.md
└── screenshots/
    ├── docker-images.png
    ├── dockerhub-repository.png
    ├── docker-volumes.png
    ├── docker-network.png
    └── docker-compose.png
```

## Docker Image

The application image is publicly available on Docker Hub.

**Docker Hub Repository:**  
https://hub.docker.com/r/phillwick/love-calculator

**Pull the image:**

```bash
docker pull phillwick/love-calculator:1.0
```

## Building and Running the Application

Clone the GitHub repository:

```bash
git clone https://github.com/phill21956/docker-assignment.git
```

Navigate into the project directory:

```bash
cd docker-assignment
```

Build and start the application:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

Access the application through:

```text
http://localhost:5000
```

## Docker Volumes

A named Docker volume called `love-postgres-data` is used to persist PostgreSQL database records.

This ensures that application data is retained even when the database container is stopped or removed.

The volume is mounted at:

```text
/var/lib/postgresql/data
```

To inspect the volume:

```bash
docker volume inspect love-postgres-data
```

To stop the containers without deleting the stored data:

```bash
docker compose down
```

## Docker Networking

Docker Compose automatically creates a bridge network for the application.

Both the Flask application and PostgreSQL database containers are connected to this network.

The application communicates with PostgreSQL using the database service name `db` and port `5432`.

This allows the containers to communicate without exposing the database port to the host machine.

## Docker Compose

Docker Compose manages the application and database as separate services.

**Application service (`app`):**
- Builds and runs the Flask application.
- Exposes port 5000.
- Connects to PostgreSQL through the Compose network.

**Database service (`db`):**
- Uses the official PostgreSQL 16 Alpine image.
- Stores database records in a named Docker volume.
- Uses a health check to confirm database readiness.

Start the services:

```bash
docker compose up -d
```

Stop the services:

```bash
docker compose down
```

## Screenshots

The `screenshots` folder contains evidence of the Docker implementation:

1. `docker-images.png` – Application and PostgreSQL Docker images.
2. `dockerhub-repository.png` – Published public Docker Hub repository.
3. `docker-volumes.png` – Named volume and database persistence.
4. `docker-network.png` – Application and database network connectivity.
5. `docker-compose.png` – Running application and database services.

## What I Learned

Through this assignment, I gained practical experience in:

- Creating Docker images using a Dockerfile.
- Building and running containers.
- Managing persistent data using Docker volumes.
- Understanding container-to-container communication through Docker networks.
- Using Docker Compose to manage multi-container applications.
- Publishing Docker images to Docker Hub.
- Using Git and GitHub for version control and project hosting.

## Project Links

- **GitHub:** https://github.com/phill21956/docker-assignment
- **Docker Hub:** https://hub.docker.com/r/phillwick/love-calculator
