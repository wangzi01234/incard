"""Main FastAPI application"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.api.v1.endpoints import cards, tags
from app.core.config import settings
from app.services.storage import storage


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    yield
    # Shutdown


app = FastAPI(
    title="InCard API",
    description="Everything in Card - A card-based object storage and display system",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(cards.router, prefix=settings.api_v1_prefix)
app.include_router(tags.router, prefix=settings.api_v1_prefix)

# Static files storage endpoint
@app.get("/storage/{filename:path}")
async def serve_storage(filename: str):
    """Serve stored files via proxy"""
    from fastapi.responses import Response

    file_data = await storage.get_file(filename)
    if file_data is None:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail="File not found")

    return Response(content=file_data, media_type="image/jpeg")


@app.get("/", response_class=HTMLResponse)
async def root():
    """Root endpoint with API documentation link"""
    return """
    <html>
        <head>
            <title>InCard API</title>
            <style>
                body {
                    font-family: 'Courier New', monospace;
                    background: #1a1a1a;
                    color: #e0e0e0;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }
                .container {
                    text-align: center;
                    border: 2px solid #333;
                    padding: 40px;
                    background: #222;
                }
                h1 {
                    font-size: 2rem;
                    margin-bottom: 20px;
                    border-bottom: 1px solid #444;
                    padding-bottom: 10px;
                }
                a {
                    color: #4a9eff;
                    text-decoration: none;
                    border: 1px solid #4a9eff;
                    padding: 10px 20px;
                    transition: all 0.3s;
                }
                a:hover {
                    background: #4a9eff;
                    color: #1a1a1a;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>InCard API</h1>
                <p>Everything in Card - Card-based object storage</p>
                <br>
                <a href="/docs">Open API Documentation</a>
            </div>
        </body>
    </html>
    """


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=9999,
        reload=True,
    )
