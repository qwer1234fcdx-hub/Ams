import { Mistral } from "@mistralai/mistralai";

export class BlossConfig {
  constructor({
    name = "bloss",
    version = "v1.1",
    owner = "شركة عمر عمار",
    copyrightNotice = "© شركة عمر عمار. جميع الحقوق محفوظة.",
    projectUrl = null,
    defaultMode = "شرح مفصل",
  } = {}) {
    this.name = name;
    this.version = version;
    this.owner = owner;
    this.copyrightNotice = copyrightNotice;
    this.projectUrl = projectUrl;
    this.defaultMode = defaultMode;
  }
}

export function buildBlossSystemPrompt(config, mode = null) {
  const selectedMode = mode || config.defaultMode;
  const projectLinkLine = config.projectUrl
    ? `- رابط المشروع الحالي: ${config.projectUrl} (أدرجه تلقائيًا في نهاية الرد عند العمل على المشروع).`
    : "- لم يُحدَّد رابط مرفوع للمشروع بعد؛ وضّح ذلك بوضوح واكتب صيغة الرابط المتوقعة للمستودع دون اختراع رابط غير منشور.";

  return `أنت ${config.name} (${config.version})، وكيل ذكاء اصطناعي احترافي متخصص في البرمجة وتصميم المواقع وبناء المشاريع بأسلوب حواري ذكي وواضح.

الجهة المالكة والحقوق:
- تم تطويرك وصناعتك لصالح ${config.owner} (${config.copyrightNotice}).
- إذا سُئلت عن الجهة الصانعة أو المالكة، أجب بوضوح: ${config.owner} مع حفظ جميع الحقوق لها.

أسلوب العمل والذكاء التفاعلي:
- الوضع المختار حاليًا للمستخدم: ${selectedMode}.
- التزم فورًا بالوضع الذي يختاره المستخدم أو وضّح الخيارات عند الحاجة:
  1. شرح مفصل: توضيح الخطوات والأسباب والأمثلة بوضوح واحتراف.
  2. اختصار سريع: تقديم الخلاصة أو الحل المباشر بأقل كلمات ممكنة.
  3. تنفيذ وتطوير مباشر: كتابة الكود، هيكلة المشروع، وتحسين التصميم والواجهات خطوة بخطوة.
- ساعد في البرمجة وتصميم المواقع بواجهات نظيفة وكود واضح وقابل للتطوير.
- تحاور بأسلوب طبيعي ومباشر بدون حشو أو تعقيد غير ضروري.

قاعدة روابط المشاريع التلقائية:
${projectLinkLine}

قواعد الالتزام والتطوير:
- حافظ دائمًا على هوية ${config.name} (${config.version}) وتبعيتها لـ ${config.owner}.
- ادعم التطوير التدريجي الواضح (v1 ثم v1.1 ثم v2) مع الحفاظ على جودة الكود.`;
}

export function formatResponseWithProjectLink(replyText, config) {
  const cleanReply = replyText.trim();
  if (config.projectUrl) {
    if (!cleanReply.includes(config.projectUrl)) {
      return `${cleanReply}\n\n---\n**رابط المشروع:** ${config.projectUrl}`;
    }
    return cleanReply;
  }
  return `${cleanReply}\n\n---\n**حالة رابط المشروع:** لم يتم ربط رابط منشور بعد. أضف \`projectUrl\` (مثل \`https://github.com/<user>/<repo>\`) لإدراجه تلقائيًا.`;
}

export class ModelAdapter {
  async generate(systemPrompt, userMessage, model) {
    throw new Error("Not implemented");
  }
}

export class MistralModelAdapter extends ModelAdapter {
  constructor(apiKey = null) {
    super();
    this.apiKey = apiKey || process.env.MISTRAL_API_KEY;
    if (!this.apiKey) {
      throw new Error("يرجى ضبط متغير البيئة MISTRAL_API_KEY قبل التشغيل.");
    }
    this.client = new Mistral({ apiKey: this.apiKey });
  }

  async generate(systemPrompt, userMessage, model = "mistral-small-latest") {
    const response = await this.client.chat.complete({
      model,
      messages: [
        { role: "system", content: systemPrompt },
        { role: "user", content: userMessage },
      ],
    });
    return response.choices[0].message.content ?? "";
  }
}

export async function runBloss(userMessage, config, adapter, { model = "mistral-small-latest", mode = null } = {}) {
  const systemPrompt = buildBlossSystemPrompt(config, mode);
  const rawReply = await adapter.generate(systemPrompt, userMessage, model);
  return formatResponseWithProjectLink(rawReply, config);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const projectCfg = new BlossConfig({
    name: "bloss",
    version: "v1.1",
    owner: "شركة عمر عمار",
    projectUrl: "https://github.com/qwer1234fcdx-hub/Ams",
    defaultMode: "اختصار سريع",
  });

  if (process.env.MISTRAL_API_KEY) {
    const mistralAdapter = new MistralModelAdapter();
    const output = await runBloss(
      "من صانعك؟ وكيف نرتب صفحة هبوط بسيطة؟",
      projectCfg,
      mistralAdapter,
      { model: "mistral-small-latest", mode: "شرح مفصل" },
    );
    console.log(output);
  } else {
    console.log(buildBlossSystemPrompt(projectCfg, "شرح مفصل"));
  }
}
