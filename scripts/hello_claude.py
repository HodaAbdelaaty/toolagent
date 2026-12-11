"""Smallest possible Claude call: proves the key, SDK and config all work."""

import time

from anthropic import Anthropic

from toolagent.config import load_config
from toolagent.logging_utils import TraceLogger


def main() -> None:
    cfg = load_config()
    client = Anthropic(api_key=cfg.api_key)
    logger = TraceLogger()

    start = time.perf_counter()
    response = client.messages.create(
        model=cfg.model,
        max_tokens=cfg.max_tokens,
        messages=[{"role": "user", "content": "Say hello in one short sentence."}],
    )
    latency_ms = round((time.perf_counter() - start) * 1000)

    logger.log(
        "api_call",
        model=cfg.model,
        stop_reason=response.stop_reason,
        input_tokens=response.usage.input_tokens,
        output_tokens=response.usage.output_tokens,
        latency_ms=latency_ms,
    )

    print(response.content[0].text)
    print(
        f"stop_reason={response.stop_reason} "
        f"input_tokens={response.usage.input_tokens} "
        f"output_tokens={response.usage.output_tokens} "
        f"latency_ms={latency_ms}"
    )
    print(f"trace written to {logger.path}")


if __name__ == "__main__":
    main()
