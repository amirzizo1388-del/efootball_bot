import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler
from telegram.constants import ChatMemberStatus

# --- Configuration ---
TOKEN = "8579243065:AAEw6I68C-Zj5mtSErrARA25l0uJDDJuCA8"
ADMIN_ID = "@ZIZO_AT"
CHANNELS = ["@eFootball_Sport_News", "@eFootball_Sport_Gp"]

# --- Full Text Database (NO SHORTENING) ---
TEXTS = {
    "welcome_fa": (
        "به ربات راهنمای ای فوتبال خوش آمدید\n"
        "این ربات چی میکنه؟\n"
        "هر چیزی که اطلاعات کافی و مشکلی در ای فوتبال داشته باشید ما به صورت خلاصه و مفید بهتون توضیح میدیم تا مشکل و خواسته شما برطرف بشه👉🏻⚡\n\n"
        "همه اطلاعات ای فوتبال رو به صورت گزینه ای این زیر میزارم و هر کدوم رو خواستی انتخاب کن تا اطلاعات مربوط به اون گزینه واسه تو به سادگی بالا بیاد✔️"
    ),
    "shop_point": (
        "Efootball points ✔️\n\n"
        "شما با پوینت هایی که از ایونت ها و جشنواره ها میگیرید میتونید کار های زیادی کنید✅\n\n"
        "یکسری شوتایم و هایلایت هستن که با پرداخت بین 5000 تا 15000 پوینت میتونید بگیرید(مقدار پوینت فعلا همین قدر هست!)👉🏻\n\n"
        "علاوه بر اون اگر ریجن شما ژاپن باشه میتونید توی بخش پوینت هفته به هفته یا چند روزی یک بار 25 کوین رایگان بگیرید که کمک نسبتا خوبیه براتون✅\n\n"
        "▪️روش گرفتن 25 سکه(برای ریجن ژاپن) در بخش پوینت: روی 25 تا کلیک کنید و به سایت کونامی میرید(فیلتر شکن حتما خاموش باشه) نیاز به جمیل و رمز اکانتتون دارید تا بتونید ثبتش کنید و بعدش پایین سایت گزینه تایید بزنید و برگرید به اکانت و تمام✅"
    ),
    "fw_skills": (
        "Bullet Header\nEnables the player to head the ball sharply towards goal, shooting with power and accuracy even from awkward positions or when off balance.\n"
        "فارسی: بازیکن را قادر می‌سازد تا توپ را با سر به شدت به سمت دروازه بفرستد و حتی از موقعیت‌های نامناسب یا در صورت عدم تعادل، با قدرت و دقت شوت کند.\n\n"
        "Blitz Curler\nPerforms a Controlled Shot with heavy topspin while the Power Gauge is at least 50% full.\n"
        "فارسی:یک شوت کنترل‌شده با تاپ‌اسپین سنگین انجام می‌دهد در حالی که نشانگر قدرت حداقل 50٪ پر است.(یعنی شوتی میزنه که 50 درصد قدرت نشون میده یا کات ولی بیشتر از حد عمل میکنه)\n\n"
        "Low Screamer\nPerforming a Stunning Shot while the Power Gauge is under 50% full will increase the speed of the shot. A Dipping Shot will not occur.\n"
        "فارسی:انجام یک شوت خیره‌کننده در حالی که نشانگر قدرت کمتر از 50٪ پر است، سرعت شوت را افزایش می‌دهد. شوت غوطه‌ور اتفاق نمی‌افتد.\n\n"
        "Phenomenal Finishing\nIncreases the power and accuracy of finishing shots attempted from unorthodox body positions.\n"
        "فارسی:قدرت و دقت ضربات تمام‌کننده از موقعیت‌های بدنی غیرمعمول را افزایش می‌دهد.\n\n"
        "Willpower\nImproves player's shooting abilities whenever they take a shot, up to a maximum of 8 times.\n"
        "فارسی:توانایی‌های شوت‌زنی بازیکن را هر زمان که شوت می‌زند، حداکثر تا 8 بار، بهبود می‌بخشد.(8 تا شوت ک بزنی قدرت زیاد میشه همون تمام کنندگی)"
    ),
    "dribble_skills": (
        "Momentum Dribbling\nImproves player's dribbling abilities in the attacking third (deep in opposition territory).\n"
        "فارسی:توانایی دریبل بازیکن را در یک سوم تهاجمی (در عمق زمین حریف) بهبود می‌بخشد\n\n"
        "Acceleration burst\nEnables the player to perform a quick Sharp Touch while stationary or moving slowly. Special Sharp Touch motions may also be triggered\n"
        "فارسی: بازیکن را قادر می‌سازد تا در حالت سکون یا حرکت آهسته، یک ضربه سریع و دقیق (Sharp Touch) انجام دهد. حرکات ویژه ضربه سریع (Sharp Touch) نیز ممکن است فعال شوند\n\n"
        "Magnetic Feet\nWhen in possession of the ball, increases the player's ability to keep it based on the number of opponents within 5 metres (4 opponents max).\n"
        "فارسی: هنگام مالکیت توپ، توانایی بازیکن برای حفظ آن را بر اساس تعداد حریفان در فاصله 5 متری (حداکثر 4 حریف) افزایش می‌دهد"
    ),
    "defender_skills": (
        "Long-reach Tackle\nIncreases the frequency of standing tackles, even against far away opponents, while stationary or moving slowly.\n"
        "فارسی: تعداد تکل‌های ایستاده را حتی در مقابل حریفان دور، در حالت سکون یا حرکت آهسته افزایش می‌دهد.\n\n"
        "Fortress\nImproves player's defensive abilities after the second half mark, as long as the team has a goal advantage.\n"
        "فارسی:توانایی‌های دفاعی بازیکن را پس از نیمه دوم بهبود می‌بخشد، مادامی که تیم از برتری گل برخوردار باشد.\n\n"
        "Aerial Fort\nImproves player's abilities regarding aerial duels when positioned inside his own penalty box.\n"
        "فارسی: توانایی‌های بازیکن را در دوئل‌های هوایی، هنگامی که در محوطه جریمه خودی قرار دارد، بهبود می‌بخشد."
    ),
    "mf_skills": (
        "Edged Crossing\nEnables the player to put in vertically rotating crosses that fall sharply.\n"
        "فارسی:بازیکن را قادر می‌سازد تا پاس‌های چرخشی عمودی را که به شدت فرود می‌آیند، وارد دروازه کند.(همون دیوید بکامی😂)\n\n"
        "Game-changing Pass\nImproves player's passing abilities after the second half kick-off, under the circumstances that the team is either drawing or losing.\n"
        "فارسی:توانایی‌های پاس‌دهی بازیکن را پس از شروع نیمه دوم، تحت شرایطی که تیم یا مساوی می‌کند یا می‌بازد، بهبود می‌بخشد.(عوض کننده جریان بازی)\n\n"
        "Visionary Pass\nIncreases the accuracy of one-touch passes, first-time shots and traps performed by players who receive passes from the holder of this Player Skill.\n"
        "فارسی:دقت پاس‌های تک‌ضرب، شوت‌های اول و تله‌های انجام‌شده توسط بازیکنانی را که از دارنده این مهارت بازیکن پاس دریافت می‌کنند، افزایش می‌دهد.\n\n"
        "Phenomenal Pass\nIncreases the power and accuracy of passes attempted from unorthodox body positions.\n"
        "فارسی: قدرت و دقت پاس‌های انجام‌شده از موقعیت‌های بدنی غیرمعمول را افزایش می‌دهد.\n\n"
        "Attack Trigger\nIncreases all teammates' Attacking Awareness when this player has control of the ball.\n"
        "فارسی: وقتی این بازیکن کنترل توپ را در اختیار دارد، آگاهی تهاجمی همه هم‌تیمی‌ها را افزایش می‌دهد."
    ),
    "gk_skills": (
        "GK Spirit Roar\nGoalkeeper Skill that improves the physical abilities of your DF players when leading after half-time.\n"
        "فارسی:مهارت دروازه‌بانی که توانایی‌های فیزیکی بازیکنان خط دفاعی شما را هنگام پیشروی پس از نیمه اول بهبود می‌بخشد.\n\n"
        "GK Directing Defence\nGoalkeeper Skill that improves the defensive abilities of your DF players positioned deep in your own territory.\n"
        "فارسی:مهارت دروازه‌بانی که توانایی‌های دفاعی بازیکنان خط دفاعی شما را که در عمق زمین خودی قرار دارند، بهبود می‌بخشد."
    ),
    "linkup": (
        "Link up play✅\n\nکل این جریان به مربی شما بستگی داره و هر مربی یه لینک آپ خاصی داره.\n"
        "برای مثال لینک آپ کاپلو(مربی که قبلا با 750 میشد گرفتش و حتما خیلی هاتون گرفتینش) اینجوری بود که DMF رو به CF به یه پاس بلند وصل میکرد و این یه جورایی استراتژی و تکنیک برای بازیه و هر کسی که این رو داشته باشه میتونه راحت تر گل بزنه.\n"
        "لینک آپ ها خیلی مهم هستن و حتما سعی کنید توی انتخاب و گرفتن مربی به لینک آپش دقت کنید. 📌⚡"
    ),
    "playing_styles": (
        "1. Quick Counter\nحمله سریع بعد از توپ‌گیری\nپاس عمقی، دویدن پشت دفاع\nمناسب بازی تهاجمی و فشار بالا\nخوب برای: وینگر سریع، مهاجم فرارکن\nبد برای: دفاع کُند، پاس‌کاری اضافه\n👉 اگر کند بازی کنی، این سبک به کارت نمیاد. تمام.\n\n"
        "2. Long Ball Counter\nدفاع عقب + توپ بلند\nضدحمله مستقیم\nریسک کم، صبر زیاد\nخوب برای: مهاجم قدبلند یا سرعتی، تیم دفاعی\nبد برای: مالکیت توپ، پاس کوتاه\n\n"
        "3. Possession Game\nمالکیت توپ، پاس کوتاه\nحوصله، کنترل بازی\nکم‌ریسک ولی کند\nخوب برای: هافبک تکنیکی، پاس دقیق\nبد برای: ضدحمله سریع\n👉 اگه صبر نداری، این سبک برات زهره.\n\n"
        "4. Out Wide\nبازی از کناره‌ها\nسانتر زیاد\nفشار روی فول‌بک‌ها\nخوب برای: وینگر سریع، مهاجم سرزن\nبد برای: بازی مرکزی\n👉 بدون مهاجم سرزن = سبک بی‌معنی.\n\n"
        "5. Long Ball\nتوپ بلند بدون ضدحمله خاص\nفشار کمتر از Long Ball Counter\nخوب برای: بازی فیزیکی\nبد برای: سرعت و تکنیک\n👉 نسخه ضعیف‌تر و بی‌روح Long Ball Counter."
    ),
    "player_playing_style": (
        "🧤 دروازه‌بان\nOffensive Goalkeeper\nمیاد جلو، توپ‌های پشت دفاع رو جمع می‌کنه.\n👉 سرعت واکنش مهمه\nDefensive Goalkeeper\nمی‌چسبه به دروازه، امن.\n👉 ضدحمله حریف اذیتت می‌کنه\n\n"
        "🔷 دفاع وسط (CB)\nExtra Frontman\nدفاعی که یهو حمله می‌کنه.\n👉 ریسک بالا، مخصوص پلیر حرفه‌ای\n\nThe Destroyer\nقطع‌کن حمله، خشن، پرس بالا.\n👉 جای‌گیری بد = خطا و کارت\nBuild Up\nمیاد عقب توپ می‌گیره، بازی رو می‌سازه.\n👉 فشار شدید؟ نابود می‌شه\n\n"
        "🔶 دفاع کناری (RB / LB)\nOffensive Full-back\nحمله می‌کنه، اضافه می‌شه.\n👉 پشتش خالی می‌مونه\nDefensive Full-back\nمی‌مونه عقب، امن.\n👉 تو حمله انتظار نداشته باش\nFull-back Finisher\nمی‌ره داخل محوطه، شوت می‌زنه.\n\n"
        "🟢 هافبک‌های هجومی (AMF / CMF)\nCreative Playmaker\nمغز تیم، پاس کلیدی.\n👉 فشار بخوره، خاموش می‌شه\nClassic No.10\nثابت، تکنیکی، بازی قدیمی.\n👉 دفاع نمی‌کنه، توقع نداشته باش\nHole Player\nیهو می‌زنه تو محوطه، خطرناک.\n👉 بدون پوشش دفاعی ریسکه\n\n"
        "🟡 هافبک‌های میانی و دفاعی (CMF / DMF)\nBox-to-Box\nهمه‌جا هست، پرانرژی.\n👉 اگر استقامت پایین باشه، افتضاح\nOrchestrator\nریتم بازی دستشه، پاس‌ساز عمیق.\n👉 کند بازی می‌کنه، عجله نکن\nAnchor Man\nمیخ وسط زمین، نمی‌ره جلو.\n👉 کسل‌کننده ولی حیاتی\n\n"
        "🔵 وینگرها / کناره‌ها (LWF / RWF / RMF / LMF)\nProlific Winger\nچسبیده به خط، دریبل و سانتر.\n👉 ضدحمله دوست‌داشتنی\nRoaming Flank\nمی‌زنه داخل، آزاد بازی می‌کنه.\n👉 شلوغی وسط رو زیاد می‌کنه\nCross Specialist\nفقط سانتر دقیق.\n👉 مهاجم سرزن نداشته باشی = آشغال\n\n"
        "🔴 مهاجم‌ها (CF / SS)\nGoal Poacher\nهمیشه پشت دفاعه، فرار می‌کنه، تموم‌کننده.\n👉 بدون پاس عمقی = بی‌فایده\nDummy Runner\nمدافع رو می‌کشه بیرون، فضا می‌سازه.\n👉 خودش گل‌زن نیست، مکمل بقیه‌ست\nFox in the Box\nداخل محوطه کمین می‌کنه، شکارچی واقعی.\n👉 بیرون باهاش کار نکن، اونجا می‌میره\nTarget Man\nتوپ نگه می‌داره، بدن می‌ذاره، پاس می‌ده.\n👉 بدون وینگر = نصفه‌کاره\nDeep-Lying Forward\nمیاد عقب، بازی‌سازی می‌کنه.\n👉 اگه تنها مهاجمه، تیمت بی‌دندونه."
    ),
    "instructions": (
        "⚙️ Individual Instructions (دستور فردی بازیکن)\n\n"
        "Anchoring\nبازیکن به موقعیت خودش می‌چسبه و ولش نمی‌کنه.\n👉 برای DMF یا CB عالیه\n❌ برای AMF = حماقت\n\n"
        "Defensive\nکمتر جلو می‌ره، اول دفاع.\n👉 فول‌بک‌ها و هافبک دفاعی\n❌ روی بازیکن خلاق = خفه‌ش می‌کنی\n\n"
        "Attacking\nآزادتر جلو می‌ره، ریسک بالا.\n👉 وینگر، فول‌بک هجومی\n❌ بدون پوشش دفاعی = خودکشی\n\n"
        "Counter Target\nتو دفاع برنمی‌گرده، جلو می‌مونه.\n👉 مهاجم سرعتی برای ضدحمله\n❌ اگه توپ نگه نمی‌داره، به درد نمی‌خوره\n\n"
        "Tight Marking\nبچسب به یه بازیکن خاص.\n👉 مهار ستاره حریف\n❌ اشتباه بزنی، کل دفاع می‌ریزه\n\n"
        "Man Marking\nمارک مستقیم بازیکن به بازیکن.\n👉 حریف تک‌ستاره\n❌ حریف پاس‌کاری؟ بدبخت می‌شی\n\n"
        "Deep Line\nخط دفاع عقب‌تر می‌ایسته.\n👉 جلوی پاس عمقی\n❌ فشار بالا؟ نابود می‌شه"
    )
}

# --- Membership Check ---
async def is_member(app, user_id):
    for ch in CHANNELS:
        try:
            m = await app.bot.get_chat_member(ch, user_id)
            if m.status in [ChatMemberStatus.LEFT, ChatMemberStatus.BANNED]: return False
        except: return False
    return True

# --- Handlers ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[InlineKeyboardButton("فارسی 🇮🇷", callback_data="l_fa"), 
           InlineKeyboardButton("English 🇬🇧", callback_data="l_en")]]
    await update.message.reply_text("Choose your language!\nزبان مد نظر رو وارد کنید!", reply_markup=InlineKeyboardMarkup(kb))

async def lang_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    lang = query.data.split("_")[1]
    context.user_data["lang"] = lang
    await query.answer()
    
    if await is_member(context.application, query.from_user.id):
        await show_main_menu(update, context)
    else:
        name = query.from_user.first_name
        text = f"{name} عزیز باید عضو این کانال های زیر باشید ❤✅"
        kb = [[InlineKeyboardButton("Channel 1", url="https://t.me/eFootball_Sport_News")],
              [InlineKeyboardButton("Channel 2", url="https://t.me/eFootball_Sport_Gp")],
              [InlineKeyboardButton("✅ تایید عضویت", callback_data="check_join")]]
        await query.message.edit_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def show_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    photo = "https://i.postimg.cc/zvNMtyC4/file-000000008e90724389c31b9919183328.png"
    kb = [
        [InlineKeyboardButton("▪️اطلاعات مربوط به اسکیل های مخصوص", callback_data="m_skills")],
        [InlineKeyboardButton("▪️همه چیز مربوط به playing style", callback_data="m_styles")],
        [InlineKeyboardButton("▪️همه چیز در مورد بوستر ها", callback_data="m_boosters")],
        [InlineKeyboardButton("▪️لینک آپ مربی", callback_data="m_linkup")],
        [InlineKeyboardButton("▪️همه چیز در مورد پوینت ای فوتبال", callback_data="m_points")],
        [InlineKeyboardButton("▪️همه چیز در مورد player playing style", callback_data="m_pstyle")],
        [InlineKeyboardButton("▪️همه چیز در مورد individual instructions", callback_data="m_instr")]
    ]
    if query:
        # Avoid deleting if it's the first time
        try: await query.message.delete()
        except: pass
    await context.bot.send_photo(chat_id=update.effective_chat.id, photo=photo, caption=TEXTS["welcome_fa"], reply_markup=InlineKeyboardMarkup(kb))

async def service_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    data = q.data
    await q.answer()
    back = [[InlineKeyboardButton("🔙 برگشت به صفحه اصلی", callback_data="check_join")]]

    if data == "m_points":
        await context.bot.send_photo(q.message.chat_id, "https://i.postimg.cc/rmRMXRtx/Top-visual-e-Pointportal.jpg", caption=TEXTS["shop_point"], reply_markup=InlineKeyboardMarkup(back))
    
    elif data == "m_skills":
        kb = [[InlineKeyboardButton("مخصوص بازیکن های دریبلر", callback_data="s_drib")],
              [InlineKeyboardButton("مهاجمین", callback_data="s_fw")],
              [InlineKeyboardButton("مدافع", callback_data="s_def"), InlineKeyboardButton("گلر ها", callback_data="s_gk")],
              [InlineKeyboardButton("هافبک و بازیساز", callback_data="s_mf")], back[0]]
        await context.bot.send_photo(q.message.chat_id, "https://i.postimg.cc/Dwp9vyhW/Picsart-26-02-19-15-46-52-587.png", caption="مربوط به کدام بخش میخوای در مورد اسکیل های مخصوص بدونی!؟", reply_markup=InlineKeyboardMarkup(kb))
    
    elif data == "s_fw": await q.message.reply_text(TEXTS["fw_skills"], reply_markup=InlineKeyboardMarkup(back))
    elif data == "s_drib": await q.message.reply_text(TEXTS["dribble_skills"], reply_markup=InlineKeyboardMarkup(back))
    elif data == "s_def": await q.message.reply_text(TEXTS["defender_skills"], reply_markup=InlineKeyboardMarkup(back))
    elif data == "s_mf": await q.message.reply_text(TEXTS["mf_skills"], reply_markup=InlineKeyboardMarkup(back))
    elif data == "s_gk": await q.message.reply_text(TEXTS["gk_skills"], reply_markup=InlineKeyboardMarkup(back))
    
    elif data == "m_linkup":
        await context.bot.send_photo(q.message.chat_id, "https://i.postimg.cc/QxJs33VP/c6ea96bb-faf8-4405-9ca1-b28156c253bf.jpg", caption=TEXTS["linkup"], reply_markup=InlineKeyboardMarkup(back))
    
    elif data == "m_boosters":
        await context.bot.send_photo(q.message.chat_id, "https://i.postimg.cc/FHP4YVy0/IMG-20260220-140309-189.jpg", caption="توی عکس بالا همه قابلیت های بوستر داده شدن و کامل بهتون نشون میده چه بوستری چه آماری رو اضافه میکنه! ⚡👉🏻", reply_markup=InlineKeyboardMarkup(back))
    
    elif data == "m_styles":
        await q.message.reply_text(TEXTS["playing_styles"], reply_markup=InlineKeyboardMarkup(back))
    
    elif data == "m_pstyle":
        await context.bot.send_photo(q.message.chat_id, "https://i.postimg.cc/L4zFtptW/Picsart-26-02-19-15-45-58-632.jpg", caption=TEXTS["player_playing_style"], reply_markup=InlineKeyboardMarkup(back))
    
    elif data == "m_instr":
        await context.bot.send_photo(q.message.chat_id, "https://i.postimg.cc/52rrc75R/Picsart-26-02-18-17-01-11-847.jpg", caption=TEXTS["instructions"], reply_markup=InlineKeyboardMarkup(back))
    
    elif data == "check_join":
        if await is_member(context.application, q.from_user.id): await show_main_menu(update, context)
        else: await q.answer("حتما باید عضو کانال ها باشید تا ربات شروع به کار کنه ❤", show_alert=True)

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"در صورت داشتن مشکل به مدیریت مراجعه کنید:\n{ADMIN_ID}")

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CallbackQueryHandler(lang_handler, pattern="^l_"))
    app.add_handler(CallbackQueryHandler(service_handler, pattern="^(m_|s_)"))
    app.add_handler(CallbackQueryHandler(show_main_menu, pattern="^check_join$"))
    print("ZIZO Bot is running...")
    app.run_polling()
