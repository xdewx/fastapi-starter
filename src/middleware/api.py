from fastapi import FastAPI


def add_api_middleware(app: FastAPI, **kwargs):
    """Add API middleware to the FastAPI application.

    Args:
        app (FastAPI): The FastAPI application instance.
    """


def add_api_limiter_middleware(app: FastAPI, **kwargs):
    """
    docs: `https://slowapi.readthedocs.io/en/latest/`
    """
    from slowapi import Limiter, _rate_limit_exceeded_handler
    from slowapi.errors import RateLimitExceeded
    from slowapi.util import get_remote_address

    limiter = Limiter(
        key_func=get_remote_address,
        **kwargs,
    )
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
