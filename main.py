from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uuid
import os
from pdf_generator import create_pdf

from fastapi.responses import FileResponse

app = FastAPI()

# Mount static directory to serve generated files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('static/index.html')

class PDFRequest(BaseModel):
    text: str

@app.post("/generate-pdf")
async def generate_pdf(request: PDFRequest):
    try:
        filename = f"{uuid.uuid4()}.pdf"
        filepath = create_pdf(request.text, filename)
        
        # Construct download URL (assuming local development)
        # In production, this would be the domain name
        download_url = f"http://localhost:8000/{filepath}"
        
        return {
            "filename": filename,
            "download_url": download_url,
            "message": "PDF generated successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
