import http
import json
from contextlib import contextmanager
from typing import Generator
from dm_api_account.exceptions import ApiException


@contextmanager
def check_status_code_http(
    exception: type[ApiException] = ApiException,
    expected_status_code: http.HTTPStatus = http.HTTPStatus.OK,
    expected_message: str = "",
) -> Generator:
    try:
        yield
        if expected_status_code != http.HTTPStatus.OK:
            raise AssertionError(f"Ожидаемый статус код должен быть равен {expected_status_code}")
        if expected_message:
            raise AssertionError(f"Должно быть получено сообщение {expected_message}, но запрос прошел успешно")
    except exception as err:
        assert err.status == expected_status_code
        assert json.loads(err.body)["title"] == expected_message  # type: ignore[arg-type]
        # assert err.response.status_code == expected_status_code.value
        # assert err.response.json()["title"] == expected_message
