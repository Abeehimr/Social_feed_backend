import uuid
from typing import Optional
from fastapi import Depends, Request
from fastapi_users import BaseUserManager, FastAPIUsers, UUIDIDMixin, models
from fastapi_users.authentication import AuthenticationBackend, BearerTransport, JWTStrategy
from fastapi_users.db import SQLAlchemyUserDatabase
from app.db import User, get_user_db
import os
import dotenv

dotenv.load_dotenv()
secret = os.getenv("SECRET")


class UserManager(UUIDIDMixin,BaseUserManager[User,uuid.UUID]):
    reset_password_token_secret = secret
    verification_token_secret = secret


    async def on_after_register(self, user:User, request: Optional[Request] = None):
        print(f"User ({user.id}) has registerd")
        return await super().on_after_register(user, request)


    async def on_after_forgot_password(self, user:User, token:str, request: Optional[Request] = None):
        print(f"User ({user.id}) has forgot their password. Reset token: {token}")
        return await super().on_after_forgot_password(user, token, request)
    
    async def on_after_request_verify(self, user:User, token:str, request: Optional[Request] = None):
        print(f"User ({user.id}) has requested a verification email. Verification token: {token}")
        return await super().on_after_request_verify(user, token, request)




async def get_user_manager(user_db: SQLAlchemyUserDatabase = Depends(get_user_db)):
    yield UserManager(user_db)



bearer_transport = BearerTransport(tokenUrl="auth/jwt/login")
# when to login go to this endpoint

def get_jwt_strategy() -> JWTStrategy:
    return JWTStrategy(secret=secret, lifetime_seconds=3600) # 1 hr

auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy
)

fastapi_users = FastAPIUsers[User, uuid.UUID](get_user_manager, [auth_backend])
current_user = fastapi_users.current_user(active=True)

