# SWYNEX Build Application API

A simple Flask REST API for managing recruitment portal applications.

## Features
- List all applications
- Create a new application
- Update application status
- Validation for required fields, role, status, and reviewer role
- Duplicate application_id check

## Allowed Values
- role: owner, agent, requester
- status: pending, open, closed
- reviewer_role: recruiter, viewer

## API Endpoints

### 1. Home
GET /

### 2. List Applications
GET /applications

### 3. Create Application
POST /applications

Example request body:
{
  "application_id": "APPLICATION-0003",
  "role": "requester",
  "status": "pending",
  "submitted_date": "2026-12-03",
  "reviewer_role": "recruiter"
}

### 4. Update Application Status
PATCH /applications/<application_id>/status

Example request body:
{
  "status": "closed"
}

## Run Locally
pip install -r requirements.txt
python app.py

## Assumptions and Limitations

- Data is stored in memory only, so applications are lost when the server restarts.
- No database or authentication is used in this version.
- Only synthetic test data was used.
