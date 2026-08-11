from __future__ import annotations

import time
import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from structlog.contextvars import bind_contextvars, clear_contextvars


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        clear_contextvars()
<<<<<<< HEAD
        correlation_id = request.headers.get("x-request-id") or (
            f"req-{uuid.uuid4().hex[:8]}"
        )
=======

        correlation_id = request.headers.get("x-request-id")
        if not correlation_id:
            correlation_id = f"req-{uuid.uuid4().hex[:8]}"

>>>>>>> abc0a7cad16451036fd37f51ced9a2b35a93f6a8
        bind_contextvars(correlation_id=correlation_id)
        request.state.correlation_id = correlation_id

        start = time.perf_counter()
        response = await call_next(request)
<<<<<<< HEAD
        response.headers["x-request-id"] = correlation_id
        response.headers["x-response-time-ms"] = str(
            round((time.perf_counter() - start) * 1000, 2)
        )
=======

        processing_time_ms = int((time.perf_counter() - start) * 1000)
        response.headers["x-request-id"] = correlation_id
        response.headers["x-response-time-ms"] = str(processing_time_ms)

>>>>>>> abc0a7cad16451036fd37f51ced9a2b35a93f6a8
        return response
