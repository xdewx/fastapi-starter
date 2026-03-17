from fastapi import FastAPI


def add_auth_middleware(app: FastAPI, **kwargs):
    """Add authentication middleware to the FastAPI application.

    Args:
        app (FastAPI): The FastAPI application instance.
    """
