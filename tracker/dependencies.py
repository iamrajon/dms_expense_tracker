from fastapi import Header, HTTPException, status

def get_user_id(x_user_id: str = Header(...)) -> int:
    """Extract User Id from Header"""
    try:
        return int(x_user_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid User Id")