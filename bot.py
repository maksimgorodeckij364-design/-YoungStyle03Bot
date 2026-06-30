from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.request import HTTPXRequest

TOKEN = "8102382081:AAFj_Mx2zv02mZPm1S3td9R8kSyvW6RlkwM"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    buttons = [
        [InlineKeyboardButton("👕 Каталог", callback_data="catalog")],
        [InlineKeyboardButton("🔥 Акции", callback_data="sale")],
        [InlineKeyboardButton("📏 Размеры", callback_data="size")],
        [InlineKeyboardButton("📩 Заказать", callback_data="order")]
    ]

    keyboard = InlineKeyboardMarkup(buttons)

    await update.message.reply_text(
        "🔥 YOUNG STYLE_03 🔥\n\n"
        "Молодёжная одежда в стиле streetwear\n\n"
        "Выберите раздел:",
        reply_markup=keyboard
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()


    if query.data == "catalog":

        await query.message.reply_text(
            "👕 КАТАЛОГ YOUNG STYLE_03\n\n"
            "🖤 Oversize футболка — 7990₸\n"
            "Размеры: S M L XL\n\n"
            "🖤 Худи Black — 14990₸\n"
            "Размеры: M L XL\n\n"
            "🖤 Штаны Street — 11990₸"
        )


    elif query.data == "sale":

        await query.message.reply_text(
            "🔥 АКЦИЯ\n\n"
            "2+1 до конца июля\n\n"
            "Покупаешь 2 вещи — третья в подарок 🎁"
        )


    elif query.data == "size":

        await query.message.reply_text(
            "📏 РАЗМЕРЫ\n\n"
            "S — маленький\n"
            "M — средний\n"
            "L — большой\n"
            "XL — оверсайз"
        )


    elif query.data == "order":

        await query.message.reply_text(
            "📩 Заказ:\n\n"
            "Напишите менеджеру:\n"
            "@YOUNG_STYLE_03"
        )


request = HTTPXRequest(
    connect_timeout=30,
    read_timeout=30,
    write_timeout=30
)


app = Application.builder()\
    .token(TOKEN)\
    .request(request)\
    .build()


app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))


print("🔥 YOUNG STYLE_03 бот запущен!")

app.run_polling()