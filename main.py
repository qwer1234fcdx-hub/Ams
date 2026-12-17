import os
import sys

try:
    from mistralai.client import Mistral
except ImportError:
    from mistralai import Mistral


def _content_to_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(getattr(chunk, "text", "") for chunk in content)
    return ""


def main() -> None:
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        sys.exit("MISTRAL_API_KEY is not set. Run: export MISTRAL_API_KEY=your_key")

    client = Mistral(api_key=api_key)

    response = client.chat.complete(
        model="mistral-small-latest",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "أهلاً! اكتب جملة قصيرة تشرح ماذا تستطيع أن تفعل."},
        ],
    )

    print(_content_to_text(response.choices[0].message.content))


if __name__ == "__main__":
    main()
