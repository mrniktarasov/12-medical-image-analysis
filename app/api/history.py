from fastapi import APIRouter

router = APIRouter(prefix="/history", tags=["history"])


@router.get("")
def get_history() -> dict:
    return {"status": "not_implemented", "endpoint": "GET /history"}


@router.delete("")
def delete_history() -> dict:
    return {"status": "not_implemented", "endpoint": "DELETE /history"}


@router.delete("/{item_id}")
def delete_history_item(item_id: int) -> dict:
    return {
        "status": "not_implemented",
        "endpoint": f"DELETE /history/{item_id}",
        "item_id": item_id,
    }
