# POST /tools/{tool_name} 


from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def tools_home():
    return {"message": "Tools Home"}
