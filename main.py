# Intelligent Document Processing & Code Generation Suite
# Multi-tier application architecture with integrated microservices

from fastapi import FastAPI
from backend.main import application as backend_service
from config.settings import ApplicationConfig

# Initialize primary application gateway
document_processor_api = FastAPI(
    title="Intelligent Document Processor",
    description="Advanced document analysis and code generation platform",
    version="2.0.0"
)

@document_processor_api.get("/")
async def application_status():
    """Root endpoint providing system health information."""
    return {
        "service": "Document Processing & Code Generation Suite",
        "status": "operational",
        "version": "2.0.0"
    }

# Mount backend services under versioned API path
document_processor_api.mount("/v1/services", backend_service)