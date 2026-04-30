# 2026 Mekarge OSS and Maintainers
# Licensed under the MIT License. See LICENSE file in the project root
# for full license information.

from collections.abc import Callable

from fastmcp.server.auth import AuthContext


def require_context(key, expected_value) -> Callable[[AuthContext], bool]:
    """
    Return an AuthContext predicate that validates the Mekarge MCP Server
    Context claim.
    """

    def check(ctx: AuthContext) -> bool:
        if ctx.token is None:
            return False
        context = ctx.token.claims.get("context", {})
        values = context.get(key, [])
        return expected_value in values

    return check
