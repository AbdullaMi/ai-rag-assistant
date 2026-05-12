# AI RAG Assistant Setup Guide

## Prerequisites
- Python 3.8+
- Node.js 16+
- npm

## Backend Setup

### 1. Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Create a `.env` file in the backend directory with the following variables:
```
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=your_index_name
OPENROUTER_API_KEY=your_openrouter_api_key
```

### 3. Run the Backend Server
```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`

## Frontend Setup

### 1. Install Node Dependencies
```bash
cd frontend
npm install
```

### 2. Run the Development Server
```bash
npm start
```

The frontend will be available at `http://localhost:4200`

## Application Features

### Upload PDF
1. Navigate to the "Upload PDF" tab
2. Select a PDF file from your computer
3. Click "Upload" to process the PDF
4. The system will extract text, create chunks, and generate embeddings

### Chat with AI
1. Navigate to the "Chat" tab
2. Ask questions about the uploaded PDF
3. The AI will search relevant chunks and provide answers based on the document content

## API Endpoints

### POST /upload
Uploads and processes a PDF file
- Request: multipart/form-data with file field
- Response: `{ "message": string, "chunks": number }`

### POST /chat
Asks a question about the uploaded PDF
- Request: query parameter `question`
- Response: `{ "question": string, "answer": string }`

## Troubleshooting

### Backend Issues
- **Module not found errors**: Run `pip install -r requirements.txt` again
- **API key errors**: Verify your .env file has correct API keys
- **Connection errors**: Ensure backend is running on port 8000

### Frontend Issues
- **CORS errors**: Backend should have CORS enabled (it does by default)
- **API connection errors**: Check that backend URL is correct in `api.service.ts`
- **Module errors**: Run `npm install` again

## Project Structure

```
backend/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables
└── services/
    ├── pdf_service.py   # PDF text extraction
    ├── chunk_service.py # Text chunking
    ├── embedding_service.py  # Text embeddings
    ├── vector_service.py     # Pinecone integration
    └── llm_service.py        # OpenRouter LLM integration

frontend/
├── package.json         # Node dependencies
├── angular.json         # Angular configuration
├── src/
│   ├── index.html       # Main HTML
│   ├── main.ts          # Angular bootstrap
│   ├── styles.css       # Global styles
│   └── app/
│       ├── app.module.ts      # Main module
│       ├── app-routing.module.ts # Routing
│       ├── app.component.*    # Root component
│       ├── services/
│       │   └── api.service.ts # HTTP API service
│       └── pages/
│           ├── upload/        # PDF upload component
│           └── chat/          # Chat component
```
