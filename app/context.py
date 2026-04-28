# 2026 Mekarge OSS and Maintainers
# Licensed under the MIT License. See LICENSE file in the project root for full license information.

from fastmcp.server.auth import AuthContext
from typing import Callable


def require_context(key, expected_value) -> Callable[[AuthContext], bool]:
    """Mekarge Contexts"""

    def check(ctx: AuthContext) -> bool:
        if ctx.token is None:
            return False
        context = ctx.token.claims.get("context", {})
        values = context.get(key, [])
        return expected_value in values

    return check
