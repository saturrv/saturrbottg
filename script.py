import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile
from aiogram.filters import Command

TOKEN = "8505086411:AAFc0Mqxno0NSfAJ5Nd3O45QpzdlCI7K2rg"  # ⚠️ Не держи токен открыто — всегда скрывай его!

bot = Bot(token=TOKEN)
dp = Dispatcher()


# --- Главное меню ---
def main_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Shop 🛍️", callback_data="shop"),
        ],
        [
            InlineKeyboardButton(
                text="Reviews ✅",
                url="https://t.me/saturrshop/20"
            ),
            InlineKeyboardButton(
                text="Support 🔎",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(
                text="Guarantee 🔄",
                url="https://telegra.ph/Guarantees-11-13-3"
            ),
            InlineKeyboardButton(
               text="TG Group 📩",
                url="https://t.me/saturrshop"
    )
        ]
    ])


# --- Меню магазина ---
def shop_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="V-Bucks 💎", callback_data="vbucks"),
            InlineKeyboardButton(text="Minty ⛏", callback_data="minty")
        ],
        [
            InlineKeyboardButton(text="Fortnite Crew 🎁", callback_data="crew"),
            InlineKeyboardButton(text="Discord Nitro 🚀", callback_data="nitro")
        ],
        [
            InlineKeyboardButton(text="Netflix 🎥", callback_data="netflix"),
            InlineKeyboardButton(text="Spotify 🎧", callback_data="spotify")
        ],
        [
            InlineKeyboardButton(text="YouTube 🖥", callback_data="youtube"),
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def payment_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Credit or Debit card", callback_data="process"),
        ],
        [
            InlineKeyboardButton(text="Crypto", callback_data="crypto"),
        ],
        [
            InlineKeyboardButton(text="Google pay", callback_data="process"),
        ],
        [
            InlineKeyboardButton(text="ApplePay", callback_data="process")
        ],
        [
            InlineKeyboardButton(text="PayPal", callback_data="process"),

        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def btc_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="crypto")
        ]
    ])

def eth_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="crypto")
        ]
    ])

def ltc_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="crypto")
        ]
    ])

def sol_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="crypto")
        ]
    ])

def trx_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="crypto")
        ]
    ])

def crypto_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Btc", callback_data="btc"),
        ],
        [
            InlineKeyboardButton(text="Eth", callback_data="eth"),
        ],
        [
            InlineKeyboardButton(text="Ltc", callback_data="ltc"),
        ],
        [
            InlineKeyboardButton(text="Sol", callback_data="sol")
        ],
        [
            InlineKeyboardButton(text="Trx", callback_data="trx"),

        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def five_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-5-usdt-key-i10000301475014"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-5-usd-by-rewarble-key-global-i10000502992002"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def eight_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-8-usdc-key-i10000337768067"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-8-usd-by-rewarble-key-global-i10000502992018"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def fifty_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-15-usdt-key-i10000301475013"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-15-usd-by-rewarble-key-global-i10000502992012"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def twentyfive_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-25-usdt-key-i10000301475003"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-25-usd-by-rewarble-key-global-i10000502992003"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def process_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="5$", callback_data="five"),
        ],
        [
            InlineKeyboardButton(text="8$", callback_data="eight"),
        ],
        [
            InlineKeyboardButton(text="15$", callback_data="fifty"),
        ],
        [
            InlineKeyboardButton(text="25$", callback_data="twenty"),
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="payment")
        ]
    ])

# --- Подменю V-Bucks ---
def vbucks_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="💎 2800 | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="💎 5000 | 7.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="💎 13500 | 14.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="💎 27000 | 24.99$", callback_data="payment")
        ],
        [
            InlineKeyboardButton(
                text="How it works",
                url="https://t.me/saturrshop/2"
            ),
        ],
        [
            InlineKeyboardButton(text="⬅️ Назад", callback_data="shop")
        ]
    ])

def minty_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="⛏ Merry Minty Axe | 24,99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(
                text="How it works",
                url="https://t.me/saturrshop/381"
            ),
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def crew_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎁 Crew | 4.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(
                text="How it works",
                url="https://t.me/saturrorder"
            ),
        ],
        [
            InlineKeyboardButton(text="⬅️ Назад", callback_data="shop")
        ]
    ])

def nitro_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🚀 1 Month Nitro | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🚀 12 Months Nitro | 14.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def netflix_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎥 Premium 1 month | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎥 Premium 6 months | 14,99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎥 Premium 12 months | 24.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def spotify_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎧Premium 6 month | 7.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎧Premium 12 months | 14.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎧Premium lifetime | 24.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def youtube_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🖥 Premium 3 months | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🖥 Premium 6 months | 14.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🖥 Premium 12 months |24.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

# --- Команда /start ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    try:
        photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
        await message.answer_photo(
            photo=photo,
            reply_markup=main_keyboard(),
            parse_mode="HTML"
        )
    except FileNotFoundError:
        await message.answer(
            reply_markup=main_keyboard(),
            parse_mode="HTML"
        )


# --- Нажатие на кнопку "Магазин" ---
@dp.callback_query(F.data == "shop")
async def open_shop(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=shop_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=shop_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()


# --- Нажатие на кнопку "V-Bucks" ---
@dp.callback_query(F.data == "vbucks")
async def open_vbucks(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1407642497785659482/1438611124688912556/vbucks.png?ex=69178284&is=69163104&hm=65245c89fa2cf8ac1ca78ccb14c56cdac9f34e0301fc3fca58ff38d2794db8f9&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=vbucks_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=vbucks_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

@dp.callback_query(F.data == "crew")
async def open_crew(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1407642497785659482/1438611122214146178/crew.jpg?ex=69178283&is=69163103&hm=239c40e9f48a4f4a0ae29d2e1b9e11fd52f029688bdaacf740d59b2eb0e07958&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=crew_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=crew_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

@dp.callback_query(F.data == "nitro")
async def open_nitro(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1407642497785659482/1438611124227674172/nitro.png?ex=69178284&is=69163104&hm=641de2dc2686a20415b8109464df144f5d375f4f95a5c71c6018e732bb198126&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,

                parse_mode="HTML"
            ),
            reply_markup=nitro_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(

            reply_markup=nitro_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()


@dp.callback_query(F.data == "youtube")
async def open_youtube(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1407642497785659482/1438612712476114954/youtube.jpg?ex=691783fe&is=6916327e&hm=0b2b508737f682c9e90900d3d23a457602bed92ae9f833286d1d65a6c42a0097"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=youtube_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=youtube_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

@dp.callback_query(F.data == "spotify")
async def open_spotify(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1407642497785659482/1438611122583506974/spotify.jpg?ex=69178283&is=69163103&hm=85534d701eec5f15c38618c935d20c68466dfe85f2722eab3c6ebb84ca711867&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=spotify_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=spotify_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()




@dp.callback_query(F.data == "netflix")
async def open_netflix(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1407642497785659482/1438611121841111153/netflix.jpg?ex=69178283&is=69163103&hm=740a8274fcc74cfa34c8ea7ca99fdb1c2a5710af302de6f0dc00a5df0c29747f&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=netflix_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=netflix_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()



@dp.callback_query(F.data == "minty")
async def open_minty(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1407642497785659482/1438611125112541316/minty.jpg?ex=69178284&is=69163104&hm=33c6790d8a01d09bf1c276a3b7007d9a65127379b9ff612958f53a2701984021&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=minty_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=minty_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()



@dp.callback_query(F.data == "payment")
async def open_payment(callback: types.CallbackQuery):
    try:
        await callback.message.edit_reply_markup(
            reply_markup=payment_keyboard()
        )
    except Exception as e:
        # На случай, если сообщение без медиа и нужно изменить подпись тоже
        await callback.message.edit_caption(
            reply_markup=payment_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()



@dp.callback_query(F.data == "process")
async def open_process(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                caption="<b>Choose amount of order.✅ \n \nGift card key should be sent to SUPPORT.❗️ \n \nWait for support answer for instructions.💤  </b>",
                parse_mode="HTML"
            ),
            reply_markup=process_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            caption="<b>Оплата Fortnite V-Bucks 💎</b>",
            reply_markup=process_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

    @dp.callback_query(F.data == "trx")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"

            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>💠Trx payment \n\n 🌐Address: TS2vmrwZwS21eXf45U7ryERifsvwDiSkB1\n\n ✅After payment send proof of payment to support</b>",
                    parse_mode="HTML"
                ),
                reply_markup=trx_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=trx_keyboard(),
                parse_mode="HTML"
            )
    @dp.callback_query(F.data == "sol")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>💠Solana payment \n\n 🌐Address: 2peshWivgfEF3nxtcLpdnLKrnKHJE5YhNPQAewo1pLPF\n\n ✅After payment send proof of payment to support</b>",
                    parse_mode="HTML"
                ),
                reply_markup=sol_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=sol_keyboard(),
                parse_mode="HTML"
            )
    @dp.callback_query(F.data == "ltc")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>💠Litecoin payment \n\n 🌐Address: ltc1qyxd2vew4shm7p0z89q8yhxsg87c6cw83yz0dx0\n\n ✅After payment send proof of payment to support</b>",
                    parse_mode="HTML"
                ),
                reply_markup=ltc_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=ltc_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()
    @dp.callback_query(F.data == "eth")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>💠Ethereum payment \n\n 🌐Address: 0xAC51650514d271a24e5F92B5A6f903C615e22Bb0\n\n ✅After payment send proof of payment to support</b>",
                    parse_mode="HTML"
                ),
                reply_markup=eth_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=eth_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()
    @dp.callback_query(F.data == "btc")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>💠Bitcoin payment \n\n 🌐Address: bc1qs4ewudwxzuvgxh73zu35y62g3gap4hemjttf3z\n\n ✅After payment send proof of payment to support</b>",
                    parse_mode="HTML"
                ),
                reply_markup=btc_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=btc_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "crypto")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    parse_mode="HTML"
                ),
                reply_markup=crypto_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=crypto_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "twenty")
    async def twenty_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Choose amount of order.✅ \n \nGift card key should be sent to SUPPORT.❗️ \n \nWait for support answer for instructions.💤  </b>",
                    parse_mode="HTML"
                ),
                reply_markup=twentyfive_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=twentyfive_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "fifty")
    async def fifty_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Choose amount of order.✅ \n \nGift card key should be sent to SUPPORT.❗️ \n \nWait for support answer for instructions.💤  </b>",
                    parse_mode="HTML"
                ),
                reply_markup=fifty_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=five_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "eight")
    async def eight_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Choose amount of order.✅ \n \nGift card key should be sent to SUPPORT.❗️ \n \nWait for support answer for instructions.💤  </b>",
                    parse_mode="HTML"
                ),
                reply_markup=eight_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=eight_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "five")
    async def five_process(callback: types.CallbackQuery):
        try:
            photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Choose amount of order.✅ \n \nGift card key should be sent to SUPPORT.❗️ \n \nWait for support answer for instructions.💤  </b>",
                    parse_mode="HTML"
                ),
                reply_markup=five_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                reply_markup=five_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()



# --- Нажатие на "Назад" ---
@dp.callback_query(F.data == "back")
async def go_back(callback: types.CallbackQuery):
    try:
        photo = "https://cdn.discordapp.com/attachments/1260976495673999465/1439267404440932352/photo_2025-11-15_15-16-54.png?ex=6919e5b9&is=69189439&hm=bc8b99973b81b0cc8be5ce84333c1ce920b513c940f30f40965c0b467f41d16b&"
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=main_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=main_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()


# --- Запуск ---
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
