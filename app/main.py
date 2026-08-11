from fastapi import FastAPI

from app.routes.router import api_router


def create_application() -> FastAPI:
    application = FastAPI(
        title="AI Code Reviewer API",
        description="AI-powered API for automated code reviews.",
        version="0.1.0",
    )

    application.include_router(api_router)

    return application


app = create_application()