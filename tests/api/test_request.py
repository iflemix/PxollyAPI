import pytest

from pxolly_api import PxollyAPI


@pytest.mark.asyncio
async def test_api_request(pxolly_api: PxollyAPI) -> None:
    response = await pxolly_api.method("account.getInfo")
    assert isinstance(response, dict)
