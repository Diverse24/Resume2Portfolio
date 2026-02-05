# Resume2Portfolio

A full-stack web application that transforms resumes into professional portfolio websites. Upload your resume (PDF/DOCX), and the system extracts structured information using AI, then generates a beautiful portfolio website using customizable templates.

## Features

- ✅ **Resume Upload**: Support for PDF, DOCX, and TXT files with validation
- ✅ **AI-Powered Extraction**: Uses OpenAI API to extract structured data from resumes
- ✅ **Multiple Templates**: Choose from Developer and Data Scientist templates
- ✅ **Live Preview**: See your portfolio before exporting
- ✅ **Template Switching**: Switch between templates instantly
- ✅ **Export Functionality**: Download your portfolio as a standalone HTML file

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **pdfplumber** - PDF text extraction
- **python-docx** - DOCX file parsing
- **OpenAI API** - AI-powered resume data extraction

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client

## Project Structure

```
.
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── routers/                # API route handlers
│   │   ├── upload.py          # File upload endpoint
│   │   ├── parser.py          # Resume parsing endpoint
│   │   └── portfolio.py       # Portfolio generation endpoint
│   ├── services/               # Business logic
│   │   ├── resume_parser.py   # PDF/DOCX text extraction
│   │   └── ai_extractor.py    # OpenAI integration
│   ├── models/                 # Data models
│   │   └── resume_schema.py   # Pydantic schemas
│   ├── utils/                  # Utility functions
│   │   └── text_cleaner.py    # Text cleaning utilities
│   ├── templates/              # Portfolio HTML templates
│   │   ├── developer/
│   │   └── data-scientist/
│   └── requirements.txt        # Python dependencies
│
└── frontend/
    ├── app/                    # Next.js app directory
    │   ├── upload/            # Upload page
    │   ├── templates/          # Template selection page
    │   └── preview/            # Preview page
    ├── components/             # React components
    │   ├── ResumeUploader.tsx
    │   └── PortfolioRenderer.tsx
    └── package.json            # Node.js dependencies
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Node.js 18 or higher
- npm or yarn
- OpenAI API key

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - **Windows**: `venv\Scripts\activate`
   - **macOS/Linux**: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Set up environment variables:
   - Create a `.env` file in the `backend` directory
   - Add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

6. Create necessary directories:
```bash
mkdir uploads
```

7. Run the backend server:
```bash
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file (optional, defaults to localhost:8000):
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Usage

1. **Upload Resume**: 
   - Go to `http://localhost:3000/upload`
   - Upload your resume (PDF, DOCX, or TXT)
   - Wait for the system to parse and extract information

2. **Select Template**:
   - Choose between Developer or Data Scientist template
   - Click "Continue to Preview"

3. **Preview & Customize**:
   - Review your generated portfolio
   - Switch templates if needed
   - Make any final adjustments

4. **Export**:
   - Click "Export Portfolio" to download your portfolio as an HTML file
   - The file is standalone and can be hosted anywhere

## API Endpoints

### Upload
- `POST /api/upload/` - Upload a resume file
- `GET /api/upload/files` - List uploaded files

### Parser
- `POST /api/parser/parse` - Parse a resume file and extract structured data
- `POST /api/parser/extract` - Extract structured data from raw text

### Portfolio
- `GET /api/portfolio/templates` - List available templates
- `POST /api/portfolio/generate` - Generate portfolio HTML
- `POST /api/portfolio/export` - Export portfolio as downloadable file

## Environment Variables

### Backend
- `OPENAI_API_KEY` - Your OpenAI API key (required)

### Frontend
- `NEXT_PUBLIC_API_URL` - Backend API URL (default: http://localhost:8000)

## Troubleshooting

### Backend Issues

1. **OpenAI API Error**: Make sure your API key is set correctly in the `.env` file
2. **File Upload Fails**: Check that the `uploads` directory exists and has write permissions
3. **Import Errors**: Ensure all dependencies are installed: `pip install -r requirements.txt`

### Frontend Issues

1. **API Connection Error**: Verify the backend is running and `NEXT_PUBLIC_API_URL` is correct
2. **Build Errors**: Clear `.next` directory and reinstall dependencies
3. **TypeScript Errors**: Run `npm install` to ensure all type definitions are installed

## Development

### Backend Development
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Building for Production

**Backend**: The FastAPI app can be deployed using any ASGI server (e.g., Gunicorn, Uvicorn)

**Frontend**: 
```bash
cd frontend
npm run build
npm start
```

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on the repository.
