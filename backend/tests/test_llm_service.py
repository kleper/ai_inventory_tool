import base64
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest
from openai import BadRequestError, NotFoundError, Timeout

from app.services.llm_service import ItemExtracted, LLMService

# Minimal 1x1 red PNG
TINY_PNG_BYTES = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC"
)


def _make_chunk(content=None, reasoning_content=None, empty_choices=False):
    if empty_choices:
        return SimpleNamespace(choices=[])
    delta = SimpleNamespace(content=content, reasoning_content=reasoning_content)
    return SimpleNamespace(choices=[SimpleNamespace(delta=delta)])


def _make_streaming_openai_client(chunks) -> MagicMock:
    async def _stream_gen():
        for chunk in chunks:
            yield chunk

    client = MagicMock()
    client.chat = MagicMock()
    client.chat.completions = MagicMock()
    client.chat.completions.create = AsyncMock(return_value=_stream_gen())
    return client


@pytest.mark.asyncio
async def test_analyze_object_gemma4_sends_vision_stream_and_timeout():
    chunks = [
        _make_chunk(content=None, reasoning_content="Analyzing image..."),
        _make_chunk(content='{"name": "Ceramic Mug", '),
        _make_chunk(
            content='"description": "White coffee mug", "category": "Kitchenware", '
            '"estimated_price": 12.5, "currency_code": "USD", "meta_data": {}}'
        ),
        _make_chunk(empty_choices=True),
    ]
    mock_client = _make_streaming_openai_client(chunks)

    service = LLMService(
        api_key="sk-test-sustrato",
        base_url="https://llm.sustrato.red/v1",
        model="gemma-4-26b-a4b",
    )
    service.provider = "OPENAI"

    with patch("app.services.llm_service.AsyncOpenAI", return_value=mock_client) as openai_cls:
        result = await service.analyze_object(TINY_PNG_BYTES)

    assert isinstance(result, ItemExtracted)
    assert result.name == "Ceramic Mug"
    assert result.estimated_price == 12.5

    openai_kwargs = openai_cls.call_args.kwargs
    assert isinstance(openai_kwargs["timeout"], Timeout)
    assert openai_kwargs["timeout"].read == 300.0

    call_kwargs = mock_client.chat.completions.create.call_args.kwargs
    assert call_kwargs["model"] == "gemma-4-26b-a4b"
    assert call_kwargs["response_format"] == {"type": "json_object"}
    assert call_kwargs["max_tokens"] >= 1024
    assert call_kwargs["stream"] is True

    content_blocks = call_kwargs["messages"][0]["content"]
    assert isinstance(content_blocks, list)
    assert any(
        block.get("type") == "image_url"
        and block["image_url"]["url"].startswith("data:image/png;base64,")
        for block in content_blocks
    )


@pytest.mark.asyncio
async def test_analyze_object_custom_timeout_override():
    chunks = [
        _make_chunk(
            content='{"name": "Desk", "description": "Wood desk", "category": "Furniture", "estimated_price": null, "currency_code": "USD", "meta_data": {}}'
        )
    ]
    mock_client = _make_streaming_openai_client(chunks)

    service = LLMService(
        api_key="sk-test-sustrato",
        base_url="https://llm.sustrato.red/v1",
        model="gemma-4-26b-a4b",
        timeout=450.0,
    )
    service.provider = "OPENAI"

    with patch("app.services.llm_service.AsyncOpenAI", return_value=mock_client) as openai_cls:
        result = await service.analyze_object(TINY_PNG_BYTES)

    assert result.name == "Desk"
    assert openai_cls.call_args.kwargs["timeout"].read == 450.0


def test_build_openai_client_accepts_timeout():
    service = LLMService(
        api_key="sk-test-sustrato",
        base_url="https://llm.sustrato.red/v1",
        model="gemma-4-26b-a4b",
        timeout=300.0,
    )
    client = service._build_openai_client()
    assert client.timeout.read == 300.0


@pytest.mark.asyncio
async def test_analyze_object_gpt4o_sends_vision():
    chunks = [
        _make_chunk(
            content='{"name": "Laptop", "description": "Silver laptop", '
            '"category": "Electronics", "estimated_price": 999.0, '
            '"currency_code": "USD", "meta_data": {}}'
        )
    ]
    mock_client = _make_streaming_openai_client(chunks)

    service = LLMService(
        api_key="sk-test-openai",
        base_url="https://api.openai.com/v1",
        model="gpt-4o",
    )
    service.provider = "OPENAI"

    with patch("app.services.llm_service.AsyncOpenAI", return_value=mock_client):
        result = await service.analyze_object(TINY_PNG_BYTES)

    assert result.name == "Laptop"
    call_kwargs = mock_client.chat.completions.create.call_args.kwargs
    content_blocks = call_kwargs["messages"][0]["content"]
    assert isinstance(content_blocks, list)
    assert any(block.get("type") == "image_url" for block in content_blocks)
    assert call_kwargs["response_format"] == {"type": "json_object"}
    assert call_kwargs["stream"] is True


@pytest.mark.asyncio
async def test_analyze_object_text_only_omits_image_and_response_format():
    chunks = [
        _make_chunk(
            content='{"name": "Generic Item", "description": "Inferred from context", '
            '"category": "Office", "estimated_price": null, '
            '"currency_code": "USD", "meta_data": {}}'
        )
    ]
    mock_client = _make_streaming_openai_client(chunks)

    service = LLMService(
        api_key="sk-test-groq",
        base_url="https://api.groq.com/openai/v1",
        model="llama-3.1-8b-instant",
    )
    service.provider = "OPENAI"

    with patch("app.services.llm_service.AsyncOpenAI", return_value=mock_client):
        result = await service.analyze_object(TINY_PNG_BYTES)

    assert result.name == "Generic Item"
    call_kwargs = mock_client.chat.completions.create.call_args.kwargs
    assert isinstance(call_kwargs["messages"][0]["content"], str)
    assert "response_format" not in call_kwargs
    assert call_kwargs["stream"] is True


def test_parse_json_robust():
    service = LLMService(api_key="sk-test", model="gemma-4-26b-a4b")

    assert service._parse_json_robust('{"name": "Book"}') == {"name": "Book"}
    assert service._parse_json_robust('Here:\n```json\n{"name": "Pen"}\n```') == {
        "name": "Pen"
    }

    with pytest.raises(ValueError, match="Empty response from LLM"):
        service._parse_json_robust(None)

    with pytest.raises(ValueError, match="Empty response from LLM"):
        service._parse_json_robust("   ")


@pytest.mark.asyncio
@pytest.mark.parametrize("exc_cls,status_code", [(BadRequestError, 400), (NotFoundError, 404)])
async def test_call_openai_with_retry_fails_fast_on_client_errors(exc_cls, status_code):
    req = httpx.Request("POST", "https://llm.sustrato.red/v1/chat/completions")
    resp = httpx.Response(status_code=status_code, request=req)
    err = exc_cls("client error", response=resp, body=None)

    client = MagicMock()
    client.chat = MagicMock()
    client.chat.completions = MagicMock()
    client.chat.completions.create = AsyncMock(side_effect=err)

    service = LLMService(api_key="sk-test", model="gemma-4-26b-a4b")

    with pytest.raises(exc_cls):
        await service._call_openai_with_retry(client, model="gemma-4-26b-a4b", messages=[])

    assert client.chat.completions.create.await_count == 1
