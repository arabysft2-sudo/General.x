# General.x — دليل تشغيل الوكيل الذاتي (Qwen Code مجاني / Claude OAuth / Gemini / Codex)

## الخيار الأفضل مجاناً بدون API Key (Qwen Code CLI عبر المتصفح OAuth)
على جهازك أو الـ VM أو GitHub Codespace:
```bash
# 1. تثبيت Qwen Code CLI مرة واحدة
npm install -g @qwen-code/qwen-code

# 2. تسجيل الدخول المجاني بحساب Qwen عبر المتصفح (مرة واحدة فقط)
qwen
# (اختر Qwen OAuth في القائمة، افتح الرابط في المتصفح وسجّل الدخول، ثم اخرج بـ /exit)

# 3. تشغيل الوكيل الذاتي لإنهاء Pass 3-5 لمشروع henry-molaison مع فحص البوابات تلقائياً
node scripts/run_autonomous_agent.mjs projects/henry-molaison --engine qwen-code --start-pass 3 --lang ar

# 4. رفع النتيجة لتشغيل الـ 20 جهاز Runner على GitHub Actions مجاناً
git add projects/henry-molaison && git commit -m "feat(qwen): complete Pass 3-5" && git push
```

## التشغيل داخل GitHub Actions مباشرة (بـ Claude OAuth أو API Key)
1. فكّ ضغط `general-x-autonomous-agent-patch.zip` داخل جذر مستودع `General.x` وارفعه على GitHub.
2. في **Settings → Secrets and variables → Actions** أضف أحد المفاتيح التالية:
   - `CLAUDE_CODE_OAUTH_TOKEN` (من اشتراك Claude الشهري عبر `claude setup-token` بدون فواتير API)
   - أو `GEMINI_API_KEY` (حصة Google AI Studio المجانية)
   - أو `ANTHROPIC_API_KEY` / `OPENAI_API_KEY`
3. من تبويب **Actions → General.x — Autonomous 5-Pass Agent Producer → Run workflow**:
   - اختر `project: projects/henry-molaison` و`start_pass: 3` و`auto_render: true` ليُكمل الوكيل المراحل ويطلق الـ 20 جهاز Runner تلقائياً.
