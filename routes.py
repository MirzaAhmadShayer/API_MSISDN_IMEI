from fastapi import APIRouter, Depends, HTTPException
from MyAPI.schemas import CDRRequest
from MyAPI.services import get_cdr_data
from MyAPI.auth import verify_api_key

router = APIRouter()

@router.post("/", dependencies=[Depends(verify_api_key)])
def fetch_cdr_api(request: CDRRequest):
    try:
        result = get_cdr_data(
            request.msisdn,
            request.start_date,
            request.end_date
        )
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))