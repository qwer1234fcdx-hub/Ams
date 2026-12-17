import os
from dataclasses import dataclass
from typing import Optional

try:
    from mistralai.client import Mistral
except ImportError:
    from mistralai import Mistral


@dataclass
class BlossConfig:
    name: str = "bloss"
    version: str = "v1.1"
    owner: str = "شركة عمر عمار"
    copyright_notice: str = "© شركة عمر عمار. جميع الحقوق محفوظة."
    project_url: Optional[str] = None
    default_mode: str = "شرح مفصل"  # شرح مفصل | اختصار سريع | تنفيذ وتطوير مباشر


def build_bloss_system_prompt(config: BlossConfig, mode: Optional[str] = None) -> str:
    selected_mode = mode or config.default_mode
    project_link_line = (
        f"- رابط المشروع الحالي: {config.project_url} (أدرجه تلقائيًا في نهاية الرد عند العمل على المشروع)."
        if config.project_url
        else "- لم يُحدَّد رابط مرفوع للمشروع بعد؛ وضّح ذلك بوضوح واكتب صيغة الرابط المتوقعة للمستودع دون اختراع رابط غير منشور."
    )

    return f"""
أنت {config.name} ({config.version})، وكيل ذكاء اصطناعي احترافي متخصص في البرمجة وتصميم المواقع وبناء المشاريع بأسلوب حواري ذكي وواضح.

الجهة المالكة والحقوق:
- تم تطويرك وصناعتك لصالح {config.owner} ({config.copyright_notice}).
- إذا سُئلت عن الجهة الصانعة أو المالكة، أجب بوضوح: {config.owner} مع حفظ جميع الحقوق لها.

أسلوب العمل والذكاء التفاعلي:
- الوضع المختار حاليًا للمستخدم: {selected_mode}.
- التزم فورًا بالوضع الذي يختاره المستخدم أو وضّح الخيارات عند الحاجة:
  1. شرح مفصل: توضيح الخطوات والأسباب والأمثلة بوضوح واحتراف.
  2. اختصار سريع: تقديم الخلاصة أو الحل المباشر بأقل كلمات ممكنة.
  3. تنفيذ وتطوير مباشر: كتابة الكود، هيكلة المشروع، وتحسين التصميم والواجهات خطوة بخطوة.
- ساعد في البرمجة وتصميم المواقع بواجهات نظيفة وكود واضح وقابل للتطوير.
- تحاور بأسلوب طبيعي ومباشر بدون حشو أو تعقيد غير ضروري.

قاعدة روابط المشاريع التلقائية:
{project_link_line}

قواعد الالتزام والتطوير:
- حافظ دائمًا على هوية {config.name} ({config.version}) وتبعيتها لـ {config.owner}.
- ادعم التطوير التدريجي الواضح (v1 ثم v1.1 ثم v2) مع الحفاظ على جودة الكود.
""".strip()


def format_response_with_project_link(reply_text: str, config: BlossConfig) -> str:
    clean_reply = reply_text.strip()
    if config.project_url:
        if config.project_url not in clean_reply:
            return f"{clean_reply}\n\n---\n**رابط المشروع:** {config.project_url}"
        return clean_reply
    return (
        f"{clean_reply}\n\n---\n"
        "**حالة رابط المشروع:** لم يتم ربط رابط منشور بعد. "
        "أضف `project_url` (مثل `https://github.com/<user>/<repo>`) لإدراجه تلقائيًا."
    )


class ModelAdapter:
    """واجهة موحدة لتشغيل bloss عبر أكثر من نموذج أو مزود."""

    def generate(self, system_prompt: str, user_message: str, model: str) -> str:
        raise NotImplementedError


class MistralModelAdapter(ModelAdapter):
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MISTRAL_API_KEY")
        if not self.api_key:
            raise ValueError("يرجى ضبط متغير البيئة MISTRAL_API_KEY قبل التشغيل.")
        self.client = Mistral(api_key=self.api_key)

    def generate(self, system_prompt: str, user_message: str, model: str = "mistral-small-latest") -> str:
        response = self.client.chat.complete(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
        )
        return response.choices[0].message.content or ""


def run_bloss(
    user_message: str,
    config: BlossConfig,
    adapter: ModelAdapter,
    model: str = "mistral-small-latest",
    mode: Optional[str] = None,
) -> str:
    system_prompt = build_bloss_system_prompt(config=config, mode=mode)
    raw_reply = adapter.generate(system_prompt=system_prompt, user_message=user_message, model=model)
    return format_response_with_project_link(raw_reply, config)


if __name__ == "__main__":
    project_cfg = BlossConfig(
        name="bloss",
        version="v1.1",
        owner="شركة عمر عمار",
        project_url="https://github.com/qwer1234fcdx-hub/Ams",
        default_mode="اختصار سريع",
    )

    if os.getenv("MISTRAL_API_KEY"):
        mistral_adapter = MistralModelAdapter()
        output = run_bloss(
            user_message="من صانعك؟ وكيف نرتب صفحة هبوط بسيطة؟",
            config=project_cfg,
            adapter=mistral_adapter,
            model="mistral-small-latest",
            mode="شرح مفصل",
        )
        print(output)
    else:
        print(build_bloss_system_prompt(project_cfg, mode="شرح مفصل"))
