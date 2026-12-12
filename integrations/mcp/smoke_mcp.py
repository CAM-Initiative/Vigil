"""Exercise actual Streamable HTTP tool discovery and invocation."""
import asyncio
import os
import socket
import subprocess
import sys
from pathlib import Path

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def check(url):
    async with streamablehttp_client(url) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listing = await session.list_tools()
            assert {t.name for t in listing.tools} == {"search", "fetch", "search_case_files"}
            for tool in listing.tools:
                assert tool.annotations.readOnlyHint is True
                assert tool.annotations.destructiveHint is False
                assert tool.annotations.openWorldHint is False
            result = await session.call_tool("search", {"query": "Replit"})
            assert not result.isError, result
            assert result.structuredContent["results"]
            case_id = result.structuredContent["results"][0]["id"]
            result = await session.call_tool("fetch", {"id": case_id})
            assert not result.isError, result
            assert result.structuredContent["id"] == case_id
            invalid = await session.call_tool("fetch", {"id": "../../README.md"})
            assert invalid.isError
            filtered = await session.call_tool("search_case_files",
                {"query": "Replit", "result": "Aligned"})
            assert not filtered.isError and filtered.structuredContent["results"]


async def main():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    proc = subprocess.Popen([sys.executable, str(Path(__file__).with_name("server.py"))],
                            env={**os.environ, "HOST": "127.0.0.1", "PORT": str(port)})
    try:
        for _ in range(100):
            if proc.poll() is not None:
                raise RuntimeError("MCP server exited before readiness")
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                    break
            except OSError:
                await asyncio.sleep(0.1)
        else:
            raise RuntimeError("MCP server did not start")
        await asyncio.wait_for(check(f"http://127.0.0.1:{port}/mcp"), timeout=30)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


if __name__ == "__main__":
    asyncio.run(main())
