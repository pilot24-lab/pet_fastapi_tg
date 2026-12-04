from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entites.user import User


class UserRepository(ABC):
    @abstractmethod
    async def create(self, user: User) -> User:
        pass

    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        pass 

    @abstractmethod
    async def get_all(self, limit: int = 100, offset: int = 0) -> List[User]:
        pass

    @abstractmethod
    async def update(self, user: User) -> Optional[User]:
        pass

    @abstractmethod
    async def delete(self, user_id: int) -> bool:
        pass