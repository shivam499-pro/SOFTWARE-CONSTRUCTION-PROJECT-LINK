# Digital Certificate Management System (DCMS)

A full-stack application for generating and managing digital certificates with batch processing capabilities.

## Features

- **User Authentication**: JWT-based login/register system
- **Single Certificate Generation**: Create individual certificates with PDF output
- **Batch Processing**: Upload CSV/Excel files to generate multiple certificates
- **Template Management**: Custom certificate templates
- **Public Verification**: Verify certificate authenticity via public endpoint
- **Azure Integration**: Blob storage for certificate files, Key Vault for secrets

## Tech Stack

### Backend
- Flask 3.0
- SQLAlchemy
- Flask-JWT-Extended
- Celery (async tasks)
- ReportLab (PDF generation)
- Azure Storage Blob

### Frontend
- React 18
- React Router
- TanStack Query
- Vite

## Quick Start

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
copy .env.example .env
flask db init
flask db migrate -m "initial schema"
flask db upgrade
python run.py
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

### Celery Worker (for batch jobs)

```bash
cd backend
celery -A celery_worker worker --loglevel=info
```

## API Endpoints

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/certs` - List certificates
- `POST /api/certs` - Issue certificate
- `POST /api/batch/upload` - Upload batch file
- `GET /api/batch/{id}` - Get batch status
- `GET /api/verify/{cert_id}` - Public verification

## Environment Variables

Copy `.env.example` to `.env` and configure:

- `SECRET_KEY` - Flask secret key
- `JWT_SECRET_KEY` - JWT signing key
- `DATABASE_URL` - Database connection string
- `AZURE_STORAGE_CONNECTION_STRING` - Azure Blob Storage connection
- `CELERY_BROKER_URL` - Redis connection for Celery