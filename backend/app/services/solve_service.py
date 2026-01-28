import os
import shutil
import tempfile
from fastapi import UploadFile
from app.vision.ingestor import photo_to_cards
from app.solver.solver import solver

async def solve_board_from_image(file: UploadFile):
    # Save upload to a temporary file
    # We use a tempfile so OpenCV can read it from disk easily
    suffix = os.path.splitext(file.filename)[1] if file.filename else ".jpg"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    try:
        # 1. Vision: Convert image to list of cards
        # currently this raises NotImplementedError
        cards = photo_to_cards(tmp_path)
        
        # 2. Solver: Find a set in the cards
        found, resulting_set = solver(cards)
        
        return {
            "cards_detected": cards,
            "set_found": found,
            "solution": resulting_set if found else []
        }
    finally:
        # Cleanup temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
