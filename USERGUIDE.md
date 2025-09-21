# CyberForensics Pro User Guide

## Overview
CyberForensics Pro helps investigators manage email fraud cases and digital evidence efficiently.

## How to Use

### 1. Dashboard
- View summary stats: active investigations, evidence items, threats detected, cases resolved.
- See recent alerts and investigation progress.

### 2. Create Investigation
- Go to the "Investigation" tab.
- Fill in Case ID, Investigation Type, Priority, Investigator, and Description.
- Click "Create Investigation" to save the case.

### 3. Manage Evidence
- Go to the "Evidence" tab.
- Click "Add Evidence" to open the modal.
- Fill in evidence details and click "Save".
- Evidence will appear in the table below.

### 4. Reports
- The "Reports" tab is for future features.

## Backend API
- The backend must be running for the frontend to work.
- Start the backend with:
  ```sh
  python -m uvicorn backend:app --reload
  ```
- The frontend connects to `http://localhost:8000`.

## Troubleshooting
- If you see fetch errors, ensure the backend is running and accessible.
- Make sure CORS is enabled in the backend (already set in `backend.py`).
- Use the browser console for error details.

## Support
For help, contact the developer or open an issue in your repository.
