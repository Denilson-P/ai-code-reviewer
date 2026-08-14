from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.router import api_router


def create_application() -> FastAPI:
    application = FastAPI(
        title="AI Code Reviewer API",
        description="AI-powered API for automated code reviews.",
        version="0.1.0",
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(api_router)

    return application


app = create_application()