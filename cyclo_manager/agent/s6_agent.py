#!/usr/bin/env python3
#
# Copyright 2026 ROBOTIS CO., LTD.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# Author: Hyungyu Kim

"""FastAPI application for s6-overlay agent service management API."""

from contextlib import asynccontextmanager
import logging

from cyclo_manager.agent import __version__
from cyclo_manager.agent.camera_diagnostics_process import camera_sessions
from cyclo_manager.agent.diagnostics_process import sessions
from cyclo_manager.agent.models import ErrorResponse
from cyclo_manager.agent.routers import diagnostics
from cyclo_manager.agent.routers import logs
from cyclo_manager.agent.routers import services
from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.responses import JSONResponse

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app):
    try:
        yield
    finally:
        try:
            await camera_sessions.close()
        finally:
            await sessions.close()


app = FastAPI(
    title='s6 Agent API',
    description="""
    REST API for managing s6-overlay services within a container.

    This agent provides endpoints to list, check status, and control
    s6-overlay services running in the container.
    """,
    version=__version__,
    lifespan=lifespan,
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):
    """Handle HTTP exceptions with a custom JSON error response."""
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(error=exc.detail or 'Unknown error').model_dump(),
    )


@app.get('/', tags=['root'])
async def root():
    """Root endpoint."""
    return {'message': 's6 Agent API', 'version': __version__}


# Include routers
app.include_router(services.router)
app.include_router(logs.router)
app.include_router(diagnostics.router)
