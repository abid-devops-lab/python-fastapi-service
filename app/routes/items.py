"""
Items CRUD API — simulates a realistic service endpoint.

Uses in-memory storage for Stage A (no database yet).
In Stage B, this will be backed by PostgreSQL with Alembic migrations.

Production patterns demonstrated:
  - Input validation via Pydantic models
  - Proper HTTP status codes (201 Created, 404 Not Found)
  - Structured error responses
  - Idempotent GET, non-idempotent POST/PUT/DELETE
"""

import logging

from fastapi import APIRouter, HTTPException, status

from app.models.schemas import ItemCreate, ItemResponse

logger = logging.getLogger("app.items")

router = APIRouter(prefix="/api/v1/items", tags=["items"])

# In-memory store (replaced by database in Stage B)
items_db: dict[int, dict] = {}
_next_id: int = 1


@router.get("", response_model=list[ItemResponse])
async def list_items() -> list[ItemResponse]:
    """List all items."""
    return [ItemResponse(id=k, **v) for k, v in items_db.items()]


@router.post("", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate) -> ItemResponse:
    """Create a new item."""
    global _next_id
    item_id = _next_id
    _next_id += 1
    items_db[item_id] = item.model_dump()
    logger.info("Item created: id=%d name=%s", item_id, item.name)
    return ItemResponse(id=item_id, **items_db[item_id])


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int) -> ItemResponse:
    """Get a single item by ID."""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item {item_id} not found",
        )
    return ItemResponse(id=item_id, **items_db[item_id])


@router.put("/{item_id}", response_model=ItemResponse)
async def update_item(item_id: int, item: ItemCreate) -> ItemResponse:
    """Update an existing item (full replace)."""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item {item_id} not found",
        )
    items_db[item_id] = item.model_dump()
    logger.info("Item updated: id=%d", item_id)
    return ItemResponse(id=item_id, **items_db[item_id])


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int) -> None:
    """Delete an item."""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item {item_id} not found",
        )
    del items_db[item_id]
    logger.info("Item deleted: id=%d", item_id)
