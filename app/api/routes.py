from fastapi import APIRouter
import logging

from sqlalchemy.orm import Session
from fastapi import Depends


router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/")
def home():
    logger.info("Home endpoint called")

    return {
        "message": "Welcome to AI Document Analyzer"
    }


@router.get("/users/{user_id}")
def get_user(user_id: int):
    logger.info(f"Fetching user {user_id}")

    return {
        "user_id": user_id
    }
