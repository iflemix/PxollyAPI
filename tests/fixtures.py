import asyncio
import os
from collections.abc import AsyncGenerator

import dotenv
import pytest_asyncio

from pxolly_api import PxollyAPI

dotenv.load_dotenv()


@pytest_asyncio.fixture()
async def pxolly_api() -> AsyncGenerator[PxollyAPI, None]:
    token = os.getenv("PXOLLY_API_TOKEN")
    if not token:
        raise ValueError("Not PXOLLY_API_TOKEN in .env file")

    await asyncio.sleep(0.2)

    async with PxollyAPI(token=token) as api:
        yield api
