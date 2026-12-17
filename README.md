# PxollyAPI
Библиотека для взаимодействия с API чат менеджера [Pxolly](https://vk.ru/pxolly)

## Установка
С Pypi
```
pip install pxollyapi
```
С Github
```
pip install git+https://github.com/iflemix/PxollyAPI.git
```


## Использование
Пример получения информации об аккаунте
```python
import asyncio

from pxolly_api import PxollyAPI
from pxolly_api.exceptions import PxollyException


async def main() -> None:
    try:
        api = PxollyAPI(token="access_token")
        result = await api.account.get_info()
        print(result)
    except PxollyException as exc:
        print("Ошибка", exc)
    finally:
        await api.close()


if __name__ == "__main__":
    asyncio.run(main())
```
Также можно использовать клиент через контекстный менеджер

```python
import asyncio

from pxolly_api import PxollyAPI
from pxolly_api.exceptions import PxollyException


async def main() -> None:
    async with PxollyAPI(token="access_token") as api:
        try:
            result = await api.account.get_info()
            print(result)
        except PxollyException as exc:
            print("Ошибка", exc)


if __name__ == "__main__":
    asyncio.run(main())
```

Также вместо готовых методов можно использовать сырые
```python
# Вместо
result = await api.account.get_info()

# Используем
result = await api.method("account.getInfo")
```

## Доступные категории методов
* Account
* Callback
* Chats
* Database
* Users
* Utils

## Зависимости и инструменты
* Пакетный менеджер: [uv](https://github.com/astral-sh/uv)
* Линтер: [ruff](https://github.com/astral-sh/ruff)
* HTTP клиент: [httpx](https://github.com/encode/httpx)
* Валидация: [pydantic](https://github.com/pydantic/pydantic)
* Тестирование: [pytest](https://github.com/pytest-dev/pytest), [pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio)

## Благодарность
[Полина Шатохина](https://vk.com/lilchacha)  
Помогла с ошибками и недочётами в методах, а также дала полную документацию ко всем методам 🌺

[Пхолли](https://vk.com/pxolly)  
Эпл в мире ботов ❤

[Lightman LP](https://github.com/lightmanLP)  
Помог с ревью кода, указал на многие проблемы, подсказал пути решения и дал кучу полезных советов (огромное человеческое спасибо) ✨

## Лицензия и авторство
Проект распространяется под лицензией [MIT](LICENSE)  
Copyright (C) 2026 [iflemix](https://github.com/iflemix)
