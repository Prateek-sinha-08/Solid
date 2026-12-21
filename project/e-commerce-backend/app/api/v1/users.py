from fastapi import APIRouter, status

from app.api.deps import UserServiceDep
from app.schemas.user import UserCreateRequest, UserResponse, user_to_response

router = APIRouter(prefix="/users", tags=["users"])

@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="create a new user",
)
async def create_user(
    body: UserCreateRequest,
    user_service: UserServiceDep,
) -> UserResponse:
    """
    create a new user with an initial wallet balance.

    Args:
     - body: validated registration payload.
     - service: injected user use-case service.
     """
    user = await user_service.create_user(
        name=body.name,
        email=body.email,
        initial_balance=body.initial_balance,
    )
    return user_to_response(user)

@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="get a user by id",
)

async def get_user(user_id: int, user_service: UserServiceDep) -> UserResponse:
    """Return one user; 404 if not found."""
    user = await user_service.get_user(user_id)
    return user_to_response(user)


