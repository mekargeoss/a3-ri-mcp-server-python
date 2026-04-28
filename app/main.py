# 2026 Mekarge OSS and Maintainers
# Licensed under the MIT License. See LICENSE file in the project root for full license information.

import datetime
import logging
from typing import Any
from fastmcp import FastMCP
from fastmcp.server.auth import OIDCProxy, require_scopes

from app.a3_issuer import A3Issuer

from .settings import settings
from .context import require_context

logger = logging.getLogger(__name__)


def create_server() -> FastMCP:

    issuer = A3Issuer(settings.issuer_path)

    auth = OIDCProxy(
        config_url=issuer.configuration_url(),
        client_id=settings.client_id,
        client_secret=settings.client_secret,
        audience="http://127.0.0.1:8000/mcp",
        base_url="http://127.0.0.1:8000",
        required_scopes=["mcp:call"],
        extra_authorize_params={
            "scope": "mcp:call",
            "resource": "http://127.0.0.1:8000/mcp",
        },
        enable_cimd=False,
    )

    app = FastMCP(
        name="MCP Resource Server",
        instructions="Resource Server that validates JWT access tokens",
        auth=auth,
    )

    @app.tool(auth=[require_scopes("mcp:call"), require_context("operation", "addition")])
    async def add_numbers(a: float, b: float) -> dict[str, Any]:
        """
        Add two numbers together.

        Args:
            a: The first number to add
            b: The second number to add
        """
        result = a + b
        return {
            "operation": "addition",
            "operand_a": a,
            "operand_b": b,
            "result": result,
            "timestamp": datetime.datetime.now().isoformat(),
        }

    @app.tool(
        auth=[require_scopes("mcp:call"), require_context("operation", "multiplication")]
    )
    async def multiply_numbers(x: float, y: float) -> dict[str, Any]:
        """
        Multiply two numbers together.

        Args:
            x: The first number to multiply
            y: The second number to multiply
        """
        result = x * y
        return {
            "operation": "multiplication",
            "operand_x": x,
            "operand_y": y,
            "result": result,
            "timestamp": datetime.datetime.now().isoformat(),
        }

    return app


def main() -> int:
    """
    Run the MCP Resource Server.

    This server:
    - Serves MCP tools requiring authentication
    """
    logging.basicConfig(level=logging.INFO)

    try:
        mcp_server = create_server()

        mcp_server.run(transport="streamable-http")
        return 0

    except Exception:
        logger.exception("Server error")
        return 1


if __name__ == "__main__":
    exit(main())
