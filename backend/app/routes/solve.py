from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.solve_service import solve_board_from_image

router = APIRouter()

@router.post("/solve")
async def solve_route(file: UploadFile = File(...)):
    """
    Upload an image of a Set game board.
    Returns the detected cards and one valid Set if found.
    """
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")

    try:
        return await solve_board_from_image(file)
    except NotImplementedError:
        raise HTTPException(status_code=501, detail="Vision module not implemented yet")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
