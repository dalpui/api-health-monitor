
# API Health Monitor

An automated API performance monitoring system built with n8n,
Flask, SQLite and Postman.

The system continuously monitors public REST APIs, evaluates
their performance, stores monitoring results and displays
historical data through a responsive web dashboard.

## Project Overview

This project was developed to gain practical experience in API
integration, workflow automation, backend development, database
management and Git version control.

The system monitors three public APIs every five minutes and
classifies their health based on HTTP status codes, response
times and response data validation.

## Features

- Automated API monitoring every five minutes
- HTTP status code verification
- Response time measurement
- JSON response validation
- Automatic API health classification
- Persistent monitoring history using SQLite
- Flask REST API with GET and POST endpoints
- Input validation and database error handling
- Real-time monitoring dashboard
- Interactive response time charts
- Health status filtering
- Automatic dashboard refresh every 30 seconds
- Responsive desktop and mobile layout
- API testing using Postman

## Dashboard

![Dashboard](screenshots/dashboard.png)

### Response Time History

![Response Time Chart](screenshots/response-chart.png)

### Monitoring History

![Monitoring History](screenshots/monitoring-history.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | REST API and web application |
| SQLite | Database storage |
| n8n | Workflow automation |
| Postman | API development and testing |
| HTML5 | Dashboard structure |
| CSS3 | Responsive interface styling |
| JavaScript | Dynamic frontend functionality |
| Chart.js | Data visualization |
| Git | Version control |
| GitHub | Source code management |

## System Architecture

```mermaid
flowchart TD
    A[JSONPlaceholder] --> D[n8n]
    B[Open-Meteo] --> D
    C[GitHub API] --> D
    D -->|HTTP POST JSON| E[Flask REST API]
    F[Postman] -->|API Testing| E
    E <-->|Database Operations| G[(SQLite)]
    H[Web Dashboard] <-->|HTTP GET JSON| E
```

For additional details, see the
[System Architecture Documentation](docs/architecture.md).

## Monitored APIs

| API | Purpose |
|---|---|
| JSONPlaceholder | Retrieve sample post data |
| Open-Meteo | Retrieve current weather data |
| GitHub API | Retrieve public repository information |

## API Health Classification

| Status | Condition |
|---|---|
| Healthy | HTTP 200, valid data and response time below 1000 ms |
| Degraded | HTTP 200, valid data and response time of 1000 ms or above |
| Unhealthy | Request failure, unexpected HTTP status or invalid response data |

## n8n Automation

The n8n workflow performs the following operations:

1. Trigger monitoring every five minutes.
2. Load the list of monitored APIs.
3. Process each API individually.
4. Record the request start time.
5. Send an HTTP request.
6. Measure response time and evaluate API health.
7. Send monitoring results to the Flask API.
8. Store the results in SQLite.
9. Continue until all APIs have been checked.

![n8n Workflow](screenshots/n8n-workflow.png)

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Monitoring dashboard |
| GET | /api/status | Server status |
| GET | /api/logs | Retrieve monitoring records |
| GET | /api/summary | Retrieve monitoring statistics |
| POST | /api/logs | Insert a monitoring record |

### Example JSON Request

POST /api/logs

```json
{
    "apiName": "GitHub",
    "url": "https://api.github.com/repos/octocat/Hello-World",
    "statusCode": 200,
    "responseTime": 450,
    "threshold": 1000,
    "validData": true,
    "health": "Healthy",
    "errorMessage": null,
    "timestamp": "2026-12-13T15:00:00Z"
}
```

## API Testing

Postman was used to test public API endpoints and the
locally developed Flask REST API.

Tests include:

- HTTP status code verification
- Response time threshold validation
- JSON response validation
- Required response data verification
- Successful database record creation
- Rejection of incomplete monitoring requests

![Postman Testing](screenshots/postman-testing.png)

A failed response time assertion indicates that an API
exceeded the configured performance threshold. It does
not necessarily indicate a system failure.

## Project Structure

```text
api-health-monitor/
├── database/
│   ├── schema.sql
│   ├── init_db.py
│   ├── db.py
│   ├── seed_db.py
│   ├── query_db.py
│   ├── analyse_db.py
│   └── test_db.py
├── docs/
│   └── architecture.md
├── postman/
│   └── api-monitor.collection.json
├── workflows/
│   └── api-monitor.workflow.json
├── screenshots/
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── dashboard.js
├── templates/
│   └── index.html
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python
- Git
- Node.js and n8n
- Postman (optional, for API testing)

The project was developed using Python 3.14 and n8n 2.46.7.

### 1. Clone the Repository

```bash
git clone https://github.com/fingolfin-23/api-health-monitor.git
cd api-health-monitor
```

Repository access is required while the repository is private.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Initialize the Database

```bash
python database/init_db.py
```

### 5. Start Flask

```bash
python app.py
```

Open the dashboard:

http://127.0.0.1:5000

### 6. Start n8n

In a separate terminal:

```bash
n8n
```

Open:

http://localhost:5678

Import the workflow from:

workflows/api-monitor.workflow.json

Verify the Flask endpoint in the Save to Database node,
test the workflow manually, and publish it to enable
scheduled monitoring.

Both Flask and n8n must remain running for automated
monitoring and database storage.

### 7. Import the Postman Collection (Optional)

Import:

postman/api-monitor.collection.json

Use the Postman Desktop application or Desktop Agent
when testing local Flask endpoints.

## Security and Error Handling

The application includes:

- Parameterized SQL queries
- Required field validation
- Data type and value validation
- Timestamp validation
- Request body size restrictions
- Database exception handling
- Server-side error logging
- Localhost-only Flask access
- Git exclusion of generated database files

## Current Limitations

- Designed for local development and personal learning.
- Both Flask and n8n must remain running.
- Authentication, HTTPS and production deployment
  are not implemented.
- Monitoring is limited to three predefined APIs.
- The frontend retrieves the complete monitoring history.
- Chart.js is loaded through an external CDN.
- API connection failure and database exception handling
  have not been fully tested.

## Future Improvements

- Email notifications for unhealthy APIs
- Custom API endpoint management
- User authentication
- API uptime reports
- Configurable monitoring intervals
- Database pagination
- Docker-based deployment
- Automated unit and integration testing

## Skills Demonstrated

- REST API development and integration
- Workflow automation
- Backend development with Python and Flask
- SQL and database management
- Frontend development
- Data visualization
- API testing and debugging
- Input validation and secure coding practices
- Git branching and pull request workflows
- Technical documentation

## Developer

**Eloi Dal Khan Khual**

Diploma in Computer Science

INTI International College Subang

GitHub: https://github.com/fingolfin-23

LinkedIn: https://www.linkedin.com/in/eloikhan
