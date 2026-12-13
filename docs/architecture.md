# System Architecture

## Overview

API Health Monitor is an automated monitoring system
that checks public REST APIs, evaluates their
performance, stores monitoring results in SQLite,
and displays historical data through a web dashboard.

## Architecture Diagram

```mermaid
flowchart TD
    A[JSONPlaceholder] --> D[n8n Automation]
    B[Open-Meteo] --> D
    C[GitHub API] --> D

    D -->|HTTP POST JSON| E[Flask REST API]
    F[Postman] -->|API Testing| E

    E <-->|Database Operations| G[SQLite Database]
    H[Web Dashboard] <-->|HTTP GET JSON| E

    I[Git and GitHub] -.-> D
    I -.-> E
    I -.-> H
```

## System Components

| Component | Responsibility |
|---|---|
| n8n | Automated API monitoring every 5 minutes |
| Postman | REST API testing |
| Flask | API endpoints and input validation |
| SQLite | Persistent monitoring data storage |
| HTML and CSS | Dashboard interface |
| JavaScript | Dynamic data retrieval and filtering |
| Chart.js | Response time visualization |
| Git | Source code version control |
| GitHub | Remote repository and collaboration |

## Data Flow

1. n8n checks three public REST APIs.
2. Response times and HTTP status codes are measured.
3. Each API result is classified as Healthy,
   Degraded or Unhealthy.
4. Results are sent to Flask through HTTP POST.
5. Flask validates the incoming JSON data.
6. Valid monitoring records are stored in SQLite.
7. The dashboard retrieves records through GET endpoints.
8. Dashboard statistics refresh every 30 seconds.

## Deployment

The application currently runs locally.

- Flask: http://127.0.0.1:5000
- n8n: http://localhost:5678
- Database: database/monitoring.db