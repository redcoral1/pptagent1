import logging
import time
from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from secretsmanager import get_aws_region, get_bedrock_model_id, get_secret

logger = logging.getLogger(__name__)


def get_bedrock_client():
    """Get a Bedrock runtime client."""
    region = get_aws_region()
    return boto3.client("bedrock-runtime", region_name=region)


def call_bedrock_converse(
    prompt: str,
    max_tokens: int = 1024,
    temperature: float = 0.7,
    model_id: str | None = None,
) -> dict[str, Any]:
    """Call AWS Bedrock Converse API.

    Args:
        prompt: The user prompt text.
        max_tokens: Maximum tokens in response.
        temperature: Sampling temperature.
        model_id: Optional model ID override.

    Returns:
        Dict with 'text' key containing response, and 'model_id' key.

    Raises:
        RuntimeError: If Bedrock call fails.
    """
    if model_id is None:
        model_id = get_bedrock_model_id()

    client = get_bedrock_client()

    messages = [{"role": "user", "content": [{"text": prompt}]}]

    inference_config = {"maxTokens": max_tokens, "temperature": temperature}

    try:
        start_time = time.time()
        response = client.converse(
            modelId=model_id,
            messages=messages,
            inferenceConfig=inference_config,
        )
        elapsed = time.time() - start_time
        logger.info("Bedrock call completed in %.2fs", elapsed)

        text = response["output"]["message"]["content"][0]["text"]
        return {"text": text, "model_id": model_id}

    except (ClientError, BotoCoreError) as exc:
        logger.exception("Bedrock call failed (%s)", model_id)
        raise RuntimeError(f"Bedrock API error: {exc}") from exc


def generate_text(
    prompt: str,
    max_tokens: int = 1024,
    temperature: float = 0.7,
) -> str:
    """Generate text using Bedrock.

    Simple wrapper that returns just the text.
    """
    result = call_bedrock_converse(
        prompt=prompt,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return result["text"]


def check_bedrock_availability() -> bool:
    """Check if Bedrock is available and configured."""
    try:
        model_id = get_bedrock_model_id()
        if not model_id:
            return False
        # Try a minimal call
        client = get_bedrock_client()
        # List foundation models to verify connectivity
        client.list_foundation_models()
        return True
    except Exception as exc:
        logger.warning("Bedrock availability check failed: %s", exc)
        return False


def get_mail_service_config() -> dict[str, Any] | None:
    """Get mail service configuration if available.

    Returns None if mail service is not configured.
    """
    mail_provider = get_secret("MAIL_PROVIDER")
    if not mail_provider:
        return None

    return {
        "provider": mail_provider,
        "from_address": get_secret("MAIL_FROM_ADDRESS"),
        "api_key": get_secret("MAIL_API_KEY"),
        "smtp_host": get_secret("SMTP_HOST"),
        "smtp_port": get_secret("SMTP_PORT"),
        "smtp_user": get_secret("SMTP_USER"),
        "smtp_password": get_secret("SMTP_PASSWORD"),
    }


def send_email(
    to_address: str,
    subject: str,
    body: str,
    html_body: str | None = None,
) -> bool:
    """Send an email through the configured mail service.

    Returns True if sent successfully, False otherwise.
    Raises RuntimeError if mail service is not configured.
    """
    config = get_mail_service_config()
    if not config:
        raise RuntimeError("Mail service is not configured")

    provider = config.get("provider", "").lower()

    if provider == "ses":
        return _send_via_ses(config, to_address, subject, body, html_body)
    elif provider == "smtp":
        return _send_via_smtp(config, to_address, subject, body, html_body)
    else:
        logger.warning("Unknown mail provider: %s", provider)
        return False


def _send_via_ses(
    config: dict[str, Any],
    to_address: str,
    subject: str,
    body: str,
    html_body: str | None,
) -> bool:
    """Send email via AWS SES."""
    try:
        region = get_aws_region()
        client = boto3.client("ses", region_name=region)

        from_address = config.get("from_address")
        if not from_address:
            raise RuntimeError("MAIL_FROM_ADDRESS not configured")

        message = {
            "Subject": {"Data": subject},
            "Body": {"Text": {"Data": body}},
        }
        if html_body:
            message["Body"]["Html"] = {"Data": html_body}

        client.send_email(
            Source=from_address,
            Destination={"ToAddresses": [to_address]},
            Message=message,
        )
        logger.info("Email sent via SES to %s", to_address)
        return True

    except (ClientError, BotoCoreError) as exc:
        logger.exception("SES send failed")
        return False


def _send_via_smtp(
    config: dict[str, Any],
    to_address: str,
    subject: str,
    body: str,
    html_body: str | None,
) -> bool:
    """Send email via SMTP."""
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText

    try:
        smtp_host = config.get("smtp_host")
        smtp_port = int(config.get("smtp_port", 587))
        smtp_user = config.get("smtp_user")
        smtp_password = config.get("smtp_password")
        from_address = config.get("from_address")

        if not all([smtp_host, smtp_user, smtp_password, from_address]):
            logger.warning("SMTP configuration incomplete")
            return False

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = from_address
        msg["To"] = to_address

        msg.attach(MIMEText(body, "plain"))
        if html_body:
            msg.attach(MIMEText(html_body, "html"))

        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)
            server.sendmail(from_address, to_address, msg.as_string())

        logger.info("Email sent via SMTP to %s", to_address)
        return True

    except Exception as exc:
        logger.exception("SMTP send failed")
        return False
