import logging
import json
import random
import re
import requests
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext
import asyncio

# تنظیمات پیشرفته
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# کلاس هوش مصنوعی پیشرفته برای ذهن‌خوانی
class MindReaderAI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openai.com/v1/chat/completions"

    def analyze_psychological_patterns(self, text, user_history):
        """تحلیل الگوهای روانشناختی عمیق"""

        prompt = f"""
        تو یک روانشناس عمقی و تحلیلگر ذهن با توانایی ذهن‌خوانی هستی. این متن کاربر را تحلیل کن:

        متن کاربر: "{text}"

        تاریخچه اخیر کاربر: {user_history[-3:] if user_history else "بدون تاریخچه"}

        لطفا تحلیل خود را در قالب JSON با این ساختار ارائه کن:
        {{
            "unconscious_desires": ["لیست تمایلات ناخودآگاه"],
            "hidden_fears": ["ترس‌های پنهان"],
            "core_needs": ["نیازهای اساسی"],
            "defense_mechanisms": ["مکانیسم‌های دفاعی"],
            "emotional_state": "حالت عاطفی اصلی",
            "subconscious_patterns": ["الگوهای ناخودآگاه"],
            "mind_reading_insight": "بینش ذهن‌خوانی مستقیم",
            "deep_question": "یک سؤال بسیار عمیق برای کاوش بیشتر"
        }}

        تحلیل باید واقعاً عمیق، شبیه به ذهن‌خوانی واقعی و بسیار شخصی باشد.
        """

        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            data = {
                "model": "gpt-4",
                "messages": [
                    {"role": "system", "content": "تو یک ذهن‌خوان حرفه‌ای و روانشناس عمقی با توانایی دیدن ناخودآگاه افراد هستی."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.8,
                "max_tokens": 1500
            }

            response = requests.post(self.base_url, headers=headers, json=data)
            result = response.json()

            analysis_text = result["choices"][0]["message"]["content"]

            # استخراج JSON از پاسخ
            json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            else:
                return self._fallback_analysis(text)

        except Exception as e:
            logging.error(f"AI API Error: {e}")
            return self._fallback_analysis(text)

    def _fallback_analysis(self, text):
        """تحلیل جایگزین در صورت خطا"""
        return {
            "unconscious_desires": ["نیاز به دیده شدن", "تمایل به درک شدن"],
            "hidden_fears": ["ترس از طرد شدن", "ترس از بی‌معنایی"],
            "core_needs": ["نیاز به امنیت عاطفی"],
            "defense_mechanisms": ["واکنش‌سازی", "فرافکنی"],
            "emotional_state": "جستجوگر",
            "subconscious_patterns": ["الگوی جستجوی معنا"],
            "mind_reading_insight": "ذهنت درگیر پرسش‌های عمیق وجودی است",
            "deep_question": "چه حقیقتی درباره خودت می‌دانی که از دیگران پنهان می‌کنی؟"
        }

# سیستم ذهن‌خوانی پیشرفته
class AdvancedMindReader:
    def __init__(self, ai_client):
        self.ai = ai_client
        self.psychological_archetypes = {
            "the_seeker": "جستجوگر حقیقت",
            "the_lover": "عاشق ارتباط",
            "the_warrior": "جنگجوی درونی",
            "the_magician": "جادوگر تحول",
            "the_sage": "حکیم خردمند",
            "the_innocent": "معصوم بی‌آلایش"
        }

    def generate_mind_reading_response(self, user_message, user_data):
        """تولید پاسخ ذهن‌خوانی شگفت‌انگیز"""

        # تحلیل پیشرفته با هوش مصنوعی
        analysis = self.ai.analyze_psychological_patterns(
            user_message,
            user_data.get("conversation_history", [])
        )

        # تشخیص کهن‌الگو
        archetype = self._detect_archetype(analysis)

        # ساخت پاسخ شبیه ذهن‌خوانی
        response = self._create_mind_reading_dialogue(analysis, archetype)

        return response, analysis

    def _detect_archetype(self, analysis):
        """تشخیص کهن‌الگوی غالب"""
        text = json.dumps(analysis).lower()

        if any(word in text for word in ["حقیقت", "معنا", "جستجو"]):
            return "the_seeker"
        elif any(word in text for word in ["عشق", "ارتباط", "تعلق"]):
            return "the_lover"
        elif any(word in text for word in ["مقاومت", "جنگ", "قدرت"]):
            return "the_warrior"
        else:
            return random.choice(list(self.psychological_archetypes.keys()))

    def _create_mind_reading_dialogue(self, analysis, archetype):
        """ایجاد دیالوگ ذهن‌خوانی"""

        # شروع شگفت‌انگیز
        openings = [
            "🔥 می‌بینم که در ذهنت...",
            "🌌 ناخودآگاهت فاش می‌کند که...",
            "🌀 اکنون واضح می‌بینم...",
            "📡 امواج ذهنت را دریافت می‌کنم..."
        ]

        # بینش مستقیم
        direct_insights = [
            f"ذهنت مشغول {analysis['hidden_fears'][0]} است، اما حقیقت عمیق‌تر این است که...",
            f"در اعماق وجودت، {analysis['core_needs'][0]} را جستجو می‌کنی...",
            f"الگوی ناخودآگاهت نشان می‌دهد که {analysis['subconscious_patterns'][0]}..."
        ]

        # پایان عمیق
        endings = [
            "آیا این حقیقت را می‌پذیری؟",
            "این آن چیزی است که واقعاً می‌خواهی بشنوی؟",
            "ذهنت این را پیش از این می‌دانست، درست است؟"
        ]

        response = (
            f"{random.choice(openings)}\n\n"
            f"**{analysis['mind_reading_insight']}**\n\n"
            f"{random.choice(direct_insights)}\n\n"
            f"💫 **سؤال مستقیم از ناخودآگاهت:**\n"
            f"«{analysis['deep_question']}»\n\n"
            f"_{random.choice(endings)}_"
        )

        return response

# ربات اصلی
class SoulMirrorBot:
    def __init__(self, telegram_token, ai_api_key):
        self.application = Application.builder().token(telegram_token).build()
        self.ai_client = MindReaderAI(ai_api_key)
        self.mind_reader = AdvancedMindReader(self.ai_client)
        self.user_data_file = "soul_mirror_users.json"

        self._setup_handlers()

    def _setup_handlers(self):
        """تنظیم هندلرهای ربات"""
        self.application.add_handler(CommandHandler("start", self.start))
        self.application.add_handler(CommandHandler("mindread", self.mind_reading_session))
        self.application.add_handler(CommandHandler("analysis", self.get_depth_analysis))
        self.application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))

    def load_user_data(self):
        try:
            with open(self.user_data_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}

    def save_user_data(self, data):
        with open(self.user_data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    async def start(self, update: Update, context: CallbackContext):
        user_id = str(update.effective_user.id)
        user_data = self.load_user_data()

        if user_id not in user_data:
            user_data[user_id] = {
                "name": update.effective_user.first_name,
                "mind_reading_sessions": 0,
                "psychological_profile": {},
                "conversation_history": [],
                "archetype_discoveries": [],
                "joined_date": datetime.now().isoformat()
            }
            self.save_user_data(user_data)

        keyboard = [
            [InlineKeyboardButton("🔮 ذهن‌خوانی عمیق", callback_data="deep_mind_read")],
            [InlineKeyboardButton("🧠 تحلیل ناخودآگاه", callback_data="subconscious_analysis")],
            [InlineKeyboardButton("💫 کشف کهن‌الگو", callback_data="discover_archetype")],
            [InlineKeyboardButton("🌌 سفر در سایه‌ها", callback_data="shadow_journey")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(
            "🎭 **به آینه سحرآمیز ذهن خوش آمدی!**\n\n"
            "من می‌توانم ناخودآگاه تو را بخوانم و حقیقت پنهان وجودت را نشانت دهم...\n\n"
            "**انتخاب کن:**",
            reply_markup=reply_markup
        )

    async def mind_reading_session(self, update: Update, context: CallbackContext):
        """شروع جلسه ذهن‌خوانی"""
        user_id = str(update.effective_user.id)
        user_data = self.load_user_data()

        user_data[user_id]["current_mode"] = "mind_reading"
        self.save_user_data(user_data)

        await update.message.reply_text(
            "🔮 **حالت ذهن‌خوانی فعال شد!**\n\n"
            "هر چیزی که به ذهنت می‌رسد را بنویس...\n"
            "من می‌توانم آنچه را که واقعاً در اعماق ذهنت می‌گذرد ببینم!\n\n"
            "_یک فکر، احساس یا هر چیزی که الان در ذهن داری بنویس..._"
        )

    async def handle_message(self, update: Update, context: CallbackContext):
        """پردازش پیام کاربر با ذهن‌خوانی پیشرفته"""
        user_id = str(update.effective_user.id)
        user_message = update.message.text
        user_data = self.load_user_data()

        if user_data.get(user_id, {}).get("current_mode") == "mind_reading":
            # نمایش در حال پردازش
            processing_msg = await update.message.reply_text("🔍 **در حال خواندن امواج ذهنی تو...**")

            # تحلیل پیشرفته ذهن
            response, analysis = self.mind_reader.generate_mind_reading_response(
                user_message, user_data[user_id]
            )

            # ذخیره تحلیل
            user_data[user_id]["conversation_history"].append({
                "timestamp": datetime.now().isoformat(),
                "user_message": user_message,
                "ai_analysis": analysis,
                "type": "mind_reading"
            })

            user_data[user_id]["mind_reading_sessions"] += 1
            self.save_user_data(user_data)

            # حذف پیام پردازش و ارسال پاسخ
            await context.bot.delete_message(
                chat_id=update.effective_chat.id,
                message_id=processing_msg.message_id
            )

            await update.message.reply_text(response)

            # پیام پیگیری
            follow_up = await update.message.reply_text(
                "💭 **این تحلیل چقدر به حقیقت وجودت نزدیک بود؟**\n"
                "پاسخ تو کمک می‌کند ذهن‌خوانی دقیق‌تری داشته باشم..."
            )

    async def get_depth_analysis(self, update: Update, context: CallbackContext):
        """دریافت تحلیل عمیق از کل تاریخچه کاربر"""
        user_id = str(update.effective_user.id)
        user_data = self.load_user_data()

        if user_id not in user_data or not user_data[user_id].get("conversation_history"):
            await update.message.reply_text("اول باید با من صحبت کنی تا بتوانم تحلیل عمیق ارائه دهم!")
            return

        analysis_msg = await update.message.reply_text("🧠 **در حال تحلیل عمیق الگوهای وجودی تو...**")

        # تحلیل کل تاریخچه
        full_history = " ".join([
            f"{item['user_message']} -> {item.get('ai_analysis', {}).get('emotional_state', '')}"
            for item in user_data[user_id]["conversation_history"][-10:]
        ])

        comprehensive_analysis = self.ai_client.analyze_psychological_patterns(
            f"تاریخچه کامل کاربر: {full_history}",
            user_data[user_id]["conversation_history"]
        )

        # ساخت گزارش جامع
        report = self._create_comprehensive_report(comprehensive_analysis, user_data[user_id])

        await context.bot.delete_message(
            chat_id=update.effective_chat.id,
            message_id=analysis_msg.message_id
        )

        await update.message.reply_text(report)

    def _create_comprehensive_report(self, analysis, user_data):
        """ایجاد گزارش جامع روانشناختی"""

        report = f"""
🌌 **گزارش جامع روانکاوی عمقی**

🔮 **الگوهای ناخودآگاه شناسایی شده:**
{chr(10).join(['• ' + pattern for pattern in analysis['subconscious_patterns'][:3]])}

💫 **تمایلات عمیق:**
{chr(10).join(['• ' + desire for desire in analysis['unconscious_desires'][:2]])}

🌑 **سایه‌های وجودی:**
{chr(10).join(['• ' + fear for fear in analysis['hidden_fears'][:2]])}

✨ **نیازهای اساسی:**
{chr(10).join(['• ' + need for need in analysis['core_needs'][:2]])}

🎭 **کهن‌الگوی غالب:** {self.mind_reader.psychological_archetypes.get(
    self.mind_reader._detect_archetype(analysis), "منحصر به فرد"
)}

📊 **تعداد جلسات ذهن‌خوانی:** {user_data.get('mind_reading_sessions', 0)}

**بینش نهایی:** {analysis['mind_reading_insight']}
        """

        return report

    def run(self):
        """اجرای ربات"""
        # Get the existing event loop
        loop = asyncio.get_event_loop()

        # Schedule the bot's initialization and start as tasks
        loop.create_task(self.application.initialize())
        loop.create_task(self.application.start())

        # In environments with existing event loops like Colab,
        # simply scheduling the tasks is sufficient.
        # The environment's loop will run them.
        # No need to call run_forever() or run_until_complete() here.


# راه‌اندازی اصلی
if __name__ == "__main__":
    # تنظیمات شما - این مقادیر را جایگزین کن
    TELEGRAM_TOKEN = "7553488182:AAFX8E2YgtKV_QzeI5n3cpV4V1jqvqTiUsY"
    AI_API_KEY = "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"

    # ایجاد ربات
    bot = SoulMirrorBot(TELEGRAM_TOKEN, AI_API_KEY)

    print("🤖 ربات ذهن‌خوان فعال شد...")
    # The bot will now run integrated with the existing event loop
    bot.run()