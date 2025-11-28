from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
import random

TELEGRAM_TOKEN = "8589442799:AAGJBEuCB5MlPDZoDev1totLacz_BP51MSY"

stress_story = []
questions_asked = False  # флаг, чтобы вопросы для осмысления задать только один раз

stress_tips = [
    "Сделай глубокий вдох на 4 секунды, задержи дыхание на 4 секунды, выдохни на 4 секунды 🧘",
    "Прогулка на свежем воздухе 10–15 минут 🚶",
    "Лёгкая растяжка или зарядка для снятия мышечного напряжения 🤸‍♂️",
    "Попрыгай на месте или потряси руками — снимает зажатость 👐",
    "Напиши на листке свои переживания и эмоции ✍️",
    "Сфокусируйся на том, что можешь контролировать, а не на том, что нет ✅",
    "Попробуй найти положительный момент даже в сложной ситуации 🌟",
    "Веди дневник благодарности: каждый день записывай 3 вещи, за которые ты благодарен 🙏",
    "Медитация или короткая визуализация спокойного места 🏖️",
    "Тёплый душ или ванна для расслабления тела 🛁",
    "Слушай спокойную или любимую музыку 🎶",
    "Закрой глаза и сосредоточься на дыхании 2–3 минуты 😌",
    "Разбей большие задачи на маленькие шаги 📋",
    "Поговори с близким человеком, которому доверяешь 👥",
    "Составь план действий, чтобы уменьшить хаос 🗂️",
    "Делай небольшие перерывы каждые 50–60 минут работы ⏳"
]
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Расскажи мне свою стрессовую ситуацию. "
        "Я помогу её осмыслить и дам советы для снижения стресса. "
        "После того как захочешь пересказ, напиши /tell"
    )

async def add_story(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global questions_asked
    text = update.message.text
    if text.startswith("/"):
        return

    stress_story.append(text)

    # ====== Вопросы для осмысления (только один раз) ======
    if not questions_asked:
        reflection_questions = [
            "Что в этой ситуации ты мог контролировать, а что нет?",
            "Что пошло хорошо, пусть немного, даже в этой ситуации?",
            "Чему ты можешь научиться из этого опыта?"
        ]
        questions_text = "\n".join([f"💡 {q}" for q in reflection_questions])
        await update.message.reply_text(f"Я тебя понял. Подумай над этим:\n{questions_text}")
        questions_asked = True

    # ====== 5 случайных упражнений/советов ======
    tips = random.sample(stress_tips, 5)
    tips_text = "\n".join([f"✅ {t}" for t in tips])
    await update.message.reply_text(f"Попробуй эти упражнения и советы:\n{tips_text}")

async def tell_story(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not stress_story:
        await update.message.reply_text("Ты ещё ничего не рассказал!")
        return

    reflection = "\n".join([
        f"- {line} ✅ Попробуй найти урок или положительное в этом."
        for line in stress_story
    ])
    tips_text = "\n".join(random.sample(stress_tips, 3))

    await update.message.reply_text(
        f"Вот твоя история с поддержкой и советами:\n\n{reflection}\n\nДополнительные советы:\n{tips_text}"
    )

async def clear_story(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global questions_asked
    stress_story.clear()
    questions_asked = False
    await update.message.reply_text("История очищена. Можешь начать новую!")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("tell", tell_story))
    app.add_handler(CommandHandler("clear", clear_story))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, add_story))

    print("Бот для преодоления стресса запущен...")
    app.run_polling()
