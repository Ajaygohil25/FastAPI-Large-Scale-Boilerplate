import importlib

import pytest


@pytest.mark.parametrize(
    "module_name",
    [
        "app.api.api_router",
        "app.api.controller.users.user_controller",
        "app.api.dto.users.schema",
        "app.config.app_config",
        "app.config.database",
        "app.dao.users.user_dao",
        "app.enum.constants",
        "app.exception.handlers",
        "app.security.auth.oauth2",
        "app.service.users.user_service",
    ],
)
def test_target_refactor_modules_are_importable(module_name: str):
    importlib.import_module(module_name)
