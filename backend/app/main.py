import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1.router import router as v1_router
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
app = FastAPI(title=settings.app_name, version="0.1.0", description="Healthcare operations coordination API. Not for clinical decision-making.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(_: Request, exc: RequestValidationError):
    details = [
        {"location": list(error.get("loc", [])), "message": error.get("msg", "Invalid value"), "type": error.get("type", "value_error")}
        for error in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"error": {"code": "validation_error", "message": "Request validation failed", "details": details}})


@app.exception_handler(HTTPException)
async def http_error_handler(_: Request, exc: HTTPException):
    code_by_status = {401: "unauthorized", 403: "forbidden", 404: "not_found", 409: "conflict"}
    message = exc.detail if isinstance(exc.detail, str) else "The request could not be completed"
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={"error": {"code": code_by_status.get(exc.status_code, "request_error"), "message": message}},
    )


@app.exception_handler(Exception)
async def unhandled_error_handler(_: Request, exc: Exception):
    logging.getLogger(__name__).exception("Unhandled API error", exc_info=(type(exc), exc, exc.__traceback__))
    return JSONResponse(status_code=500, content={"error": {"code": "internal_error", "message": "An unexpected error occurred"}})


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}


app.include_router(v1_router, prefix=f"{settings.api_v1_prefix}")
