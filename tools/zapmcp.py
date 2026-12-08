"""Small helper for talking to the Zapier MCP server from GitHub Actions.

The server address comes from the environment variable ZAPIER_MCP_URL (GitHub secret).
It is a password: this module never prints it, and every error text is scrubbed of it.
"""
import asyncio
import datetime as dt
import json
import logging
import os
import re
import sys
from contextlib import AsyncExitStack

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

logging.getLogger("mcp").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)

UNFILTERED = "everything, unfiltered: the complete raw result exactly as returned"


def secret_url():
    url = os.environ.get("ZAPIER_MCP_URL", "").strip()
    if not url:
        sys.exit("FEHLER: GitHub-Secret ZAPIER_MCP_URL fehlt (Repo → Settings → Secrets and variables → Actions).")
    return url


def scrub(text):
    """Remove the secret address (and anything that looks like a Zapier MCP URL) from text."""
    text = str(text)
    url = os.environ.get("ZAPIER_MCP_URL", "").strip()
    if url:
        text = text.replace(url, "***")
    return re.sub(r"https?://[^\s\"']*zapier\.com[^\s\"']*", "https://***zapier***", text)


class ZapierError(Exception):
    pass


class Zapier:
    """async with Zapier() as z: tools = z.tools; data = await z.call(name, args)"""

    def __init__(self, call_timeout_min=25):
        self.call_timeout = dt.timedelta(minutes=call_timeout_min)
        self.tools = {}

    async def __aenter__(self):
        self._stack = AsyncExitStack()
        try:
            read, write, _ = await self._stack.enter_async_context(
                streamablehttp_client(secret_url(), timeout=60, sse_read_timeout=self.call_timeout.total_seconds()))
            self.session = await self._stack.enter_async_context(
                ClientSession(read, write, read_timeout_seconds=self.call_timeout))
            await self.session.initialize()
            cursor = None
            while True:
                res = await self.session.list_tools(cursor) if cursor else await self.session.list_tools()
                for t in res.tools:
                    self.tools[t.name] = t
                cursor = getattr(res, "nextCursor", None)
                if not cursor:
                    break
        except BaseException as e:  # noqa: BLE001 – scrub the secret from every error
            try:
                await self._stack.aclose()
            except BaseException:  # noqa: BLE001
                pass
            raise ZapierError("Verbindung zum Zapier-MCP-Server fehlgeschlagen: " + scrub(repr(e))) from None
        return self

    async def __aexit__(self, *exc):
        try:
            await self._stack.aclose()
        except BaseException:  # noqa: BLE001
            pass
        return False

    def find(self, pattern, required=True):
        """Return the tool name matching a regex (first match, sorted), e.g. r'youtube.*upload.*video'."""
        hits = sorted(n for n in self.tools if re.search(pattern, n, re.I))
        if not hits and required:
            raise ZapierError(f"Kein Werkzeug passt zu /{pattern}/. Angeboten werden: {', '.join(sorted(self.tools))}")
        return hits[0] if hits else None

    def params(self, name):
        schema = self.tools[name].inputSchema or {}
        return schema.get("properties", {})

    def fit_args(self, name, args):
        """Keep only parameters the tool offers and coerce booleans / lists to the schema's types."""
        props = self.params(name)
        out = {}
        for k, v in args.items():
            if k not in props or v is None:
                continue
            types = _types(props[k])
            if isinstance(v, bool) and "boolean" not in types and "string" in types:
                v = "true" if v else "false"
            elif isinstance(v, list) and "array" not in types and "string" in types:
                v = ",".join(map(str, v))
            out[k] = v
        if "output_hint" in props and "output_hint" not in out:
            out["output_hint"] = UNFILTERED
        return out

    async def call(self, name, args):
        """Call a tool; returns parsed JSON (or text). Raises ZapierError on tool errors."""
        try:
            res = await self.session.call_tool(name, self.fit_args(name, args), read_timeout_seconds=self.call_timeout)
        except BaseException as e:  # noqa: BLE001
            raise ZapierError(f"{name}: " + scrub(repr(e))) from None
        text = "\n".join(getattr(c, "text", "") for c in res.content if getattr(c, "text", None))
        if res.isError:
            raise ZapierError(f"{name}: " + scrub(text)[:1500])
        try:
            return json.loads(text)
        except ValueError:
            return text

    async def api(self, name, url, method=None, querystring=None, body=None):
        """Zapier 'Make API Request' actions: returns the HTTP body of a 2xx answer, else raises."""
        args = {"url": url, "output_hint": UNFILTERED}
        if querystring:
            args["querystring"] = {k: str(v) for k, v in querystring.items()}
        if method:
            args["method"] = method
        if body is not None:
            args["body"] = json.dumps(body, ensure_ascii=False)
            args["headers"] = {"Content-Type": "application/json"}
        data = await self.call(name, args)
        status, payload = http_result(data)
        if status is None or not (200 <= int(status) < 300):
            raise ZapierError(f"{name} {method or 'GET'} {url}: HTTP {status}: {scrub(json.dumps(payload))[:800]}")
        return payload


def _types(prop):
    t = set()
    if "type" in prop:
        t |= set(prop["type"] if isinstance(prop["type"], list) else [prop["type"]])
    for sub in prop.get("anyOf", []) + prop.get("oneOf", []):
        t |= _types(sub)
    return t


def http_result(data):
    """Find {status, body} inside Zapier's nested {'results': {'results': [...]}} answer."""
    stack = [data]
    while stack:
        cur = stack.pop(0)
        if isinstance(cur, dict):
            if "status" in cur and "body" in cur:
                body = cur["body"]
                if isinstance(body, str):
                    try:
                        body = json.loads(body)
                    except ValueError:
                        pass
                return cur["status"], body
            stack.extend(cur.values())
        elif isinstance(cur, list):
            stack.extend(cur)
    return None, data


def run(coro):
    try:
        return asyncio.run(coro)
    except ZapierError as e:
        print("FEHLER:", scrub(e), file=sys.stderr)
        sys.exit(1)
