import uvicorn
from app.infrastructure import create_application

app = create_application()

if __name__ == "__main__":
    uvicorn.run(app, port=8000, reload=True)
