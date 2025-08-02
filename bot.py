import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message, BotCommand, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.enums.parse_mode import ParseMode
from aiogram.filters import Command
from aiogram.client.default import DefaultBotProperties
import funksions as f
from tahlil import analyze_skills, process_statement, process_passport, process_phone
from main import get_job_statistics, search_jobs, get_jobs_by_category, get_remote_jobs
from aiogram.fsm.context import FSMContext

# Logging sozlash
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Bot_Token = "8075262148:AAFFDH4GTeKvGPW3TnAvZKm36nUtyxxBRX0"

bot = Bot(
    token=Bot_Token,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()

async def main():
    """Bot asosiy funksiyasi"""
    await bot.set_my_commands([
        BotCommand(command="start", description="Botni ishga tushuradi"),
        BotCommand(command="ariza", description="Ishga ariza topshirish"),
        BotCommand(command="ishlar", description="Mavjud ish o'rinlari"),
        BotCommand(command="qidiruv", description="Ish o'rinlarini qidirish"),
        BotCommand(command="statistika", description="Ish o'rinlari statistikasi"),
        BotCommand(command="remote", description="Uzoq masofadan ishlash"),
        BotCommand(command="help", description="Yordam ma'lumotlari")
    ])

    # Asosiy buyruqlar
    dp.message.register(f.start_answer, Command("start"))
    dp.message.register(f.ariza_command, Command("ariza"))
    dp.message.register(show_jobs_command, Command("ishlar"))
    dp.message.register(search_jobs_command, Command("qidiruv"))
    dp.message.register(show_statistics_command, Command("statistika"))
    dp.message.register(show_remote_jobs_command, Command("remote"))
    dp.message.register(f.help_answer, Command("help"))

    # Ariza jarayoni
    dp.message.register(f.process_full_name, f.UserStates.user_full_name)
    dp.message.register(f.process_age, f.UserStates.user_age)
    dp.message.register(f.process_job, f.UserStates.user_job)
    dp.message.register(analyze_skills, f.UserStates.user_skills)
    dp.message.register(process_statement, f.UserStates.user_statement)
    dp.message.register(process_passport, f.UserStates.user_passport)
    dp.message.register(process_phone, f.UserStates.user_phone)

    # Qidiruv jarayoni
    dp.message.register(process_search_query, f.UserStates.search_query)

    try:
        logger.info("Bot ishga tushmoqda...")
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Bot xatosi: {e}")
    finally:
        await dp.fsm.storage.close()
        await bot.session.close()

async def show_jobs_command(message: Message):
    """Mavjud ish o'rinlarini ko'rsatish"""
    try:
        from main import jobs
        jobs_list = await jobs()
        
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Web Development", callback_data="category_Web Development")],
            [InlineKeyboardButton(text="Mobile Development", callback_data="category_Mobile Development")],
            [InlineKeyboardButton(text="Bot Development", callback_data="category_Bot Development")],
            [InlineKeyboardButton(text="IT Support", callback_data="category_IT Support")],
            [InlineKeyboardButton(text="Design", callback_data="category_Design")],
            [InlineKeyboardButton(text="Cybersecurity", callback_data="category_Cybersecurity")],
            [InlineKeyboardButton(text="AI/ML", callback_data="category_Artificial Intelligence")],
            [InlineKeyboardButton(text="DevOps", callback_data="category_DevOps")],
            [InlineKeyboardButton(text="Data Science", callback_data="category_Data Science")],
            [InlineKeyboardButton(text="QA Engineering", callback_data="category_Quality Assurance")]
        ])
        
        await message.answer(
            "🏢 <b>Mavjud ish o'rinlari</b>\n\n"
            "Quyidagi kategoriyalardan birini tanlang:",
            reply_markup=keyboard
        )
    except Exception as e:
        logger.error(f"Ishlar ko'rsatishda xatolik: {e}")
        await message.answer("Ishlar yuklanayotganda xatolik yuz berdi. Iltimos, keyinroq urinib ko'ring.")

async def show_job_details(callback_query: types.CallbackQuery):
    """Ish o'rinining batafsil ma'lumotlarini ko'rsatish"""
    try:
        category = callback_query.data.replace("category_", "")
        jobs_list = await get_jobs_by_category(category)
        
        if not jobs_list:
            await callback_query.answer("Bu kategoriyada ish topilmadi")
            return
        
        job = jobs_list[0]  # Birinchi ishni ko'rsatamiz
        
        requirements_text = "\n".join([f"• {req}" for req in job["requirements"]])
        preferred_skills = "\n".join([f"• {skill}" for skill in job.get("preferred_skills", [])])
        responsibilities = "\n".join([f"• {resp}" for resp in job.get("responsibilities", [])])
        benefits = "\n".join([f"• {benefit}" for benefit in job.get("benefits", [])])
        
        message_text = f"""
🏢 <b>{job['name']}</b>

📊 <b>Ma'lumotlar:</b>
• Kategoriya: {job['category']}
• Tajriba: {job['experience_level']}
• Maosh: {job['salary_range']}
• Uzoq masofadan: {'Ha' if job['remote_work'] else 'Yo\'q'}
• To'liq vaqt: {'Ha' if job['full_time'] else 'Yo\'q'}

📋 <b>Talablar:</b>
{requirements_text}

💡 <b>Qo'shimcha bilimlar:</b>
{preferred_skills}

🎯 <b>Vazifalar:</b>
{responsibilities}

✅ <b>Afzalliklar:</b>
{benefits}

📝 Ariza topshirish uchun /ariza buyrug'ini ishlating.
        """
        
        await callback_query.message.edit_text(message_text)
        
    except Exception as e:
        logger.error(f"Ish tafsilotlarini ko'rsatishda xatolik: {e}")
        await callback_query.answer("Xatolik yuz berdi")

async def search_jobs_command(message: Message, state: FSMContext):
    """Ish o'rinlarini qidirish"""
    await message.answer(
        "🔍 <b>Ish o'rinlarini qidirish</b>\n\n"
        "Qidiruv so'zini kiriting (masalan: Python, React, Design):"
    )
    await state.set_state(f.UserStates.search_query)

async def process_search_query(message: Message, state: FSMContext):
    """Qidiruv so'rovini qayta ishlash"""
    try:
        query = message.text.strip()
        results = await search_jobs(query)
        
        if not results:
            await message.answer(
                f"❌ '{query}' bo'yicha ish topilmadi.\n\n"
                "Boshqa so'z bilan qidirib ko'ring yoki /ishlar buyrug'i bilan barcha ishlarni ko'ring."
            )
            await state.clear()
            return
        
        # Natijalarni ko'rsatish
        results_text = f"🔍 <b>'{query}' bo'yicha qidiruv natijalari:</b>\n\n"
        
        for i, job in enumerate(results[:5], 1):  # Faqat ilk 5 ta natijani ko'rsatamiz
            results_text += f"{i}. <b>{job['name']}</b>\n"
            results_text += f"   💰 {job['salary_range']}\n"
            results_text += f"   📍 {job['category']}\n"
            results_text += f"   🏠 {'Uzoq masofadan' if job['remote_work'] else 'Ofisda'}\n\n"
        
        if len(results) > 5:
            results_text += f"... va yana {len(results) - 5} ta natija\n\n"
        
        results_text += "📝 Ariza topshirish uchun /ariza buyrug'ini ishlating."
        
        await message.answer(results_text)
        await state.clear()
        
    except Exception as e:
        logger.error(f"Qidiruvda xatolik: {e}")
        await message.answer("Qidiruvda xatolik yuz berdi. Iltimos, keyinroq urinib ko'ring.")
        await state.clear()

async def show_statistics_command(message: Message):
    """Ish o'rinlari statistikasini ko'rsatish"""
    try:
        stats = await get_job_statistics()
        
        categories_text = "\n".join([f"• {cat}: {count} ta" for cat, count in stats["categories"].items()])
        experience_text = "\n".join([f"• {level}: {count} ta" for level, count in stats["experience_levels"].items()])
        
        stats_text = f"""
📊 <b>Ish o'rinlari statistikasi</b>

📈 <b>Umumiy ma'lumotlar:</b>
• Jami ish o'rinlari: {stats['total_jobs']} ta
• Uzoq masofadan ishlash: {stats['remote_jobs']} ta
• To'liq vaqt: {stats['full_time_jobs']} ta
• O'rtacha maosh: {stats['average_salary_range']}

🏢 <b>Kategoriyalar bo'yicha:</b>
{categories_text}

👥 <b>Tajriba darajalari:</b>
{experience_text}

📝 Ariza topshirish uchun /ariza buyrug'ini ishlating.
        """
        
        await message.answer(stats_text)
        
    except Exception as e:
        logger.error(f"Statistika ko'rsatishda xatolik: {e}")
        await message.answer("Statistika yuklanayotganda xatolik yuz berdi.")

async def show_remote_jobs_command(message: Message):
    """Uzoq masofadan ishlash imkoniyati bo'lgan ishlarni ko'rsatish"""
    try:
        remote_jobs = await get_remote_jobs()
        
        if not remote_jobs:
            await message.answer("Hozirda uzoq masofadan ishlash imkoniyati bo'lgan ishlar mavjud emas.")
            return
        
        remote_text = "🏠 <b>Uzoq masofadan ishlash imkoniyati bo'lgan ishlar:</b>\n\n"
        
        for i, job in enumerate(remote_jobs, 1):
            remote_text += f"{i}. <b>{job['name']}</b>\n"
            remote_text += f"   💰 {job['salary_range']}\n"
            remote_text += f"   📍 {job['category']}\n"
            remote_text += f"   👥 {job['experience_level']}\n\n"
        
        remote_text += "📝 Ariza topshirish uchun /ariza buyrug'ini ishlating."
        
        await message.answer(remote_text)
        
    except Exception as e:
        logger.error(f"Uzoq masofadan ishlash ishlarini ko'rsatishda xatolik: {e}")
        await message.answer("Ma'lumotlar yuklanayotganda xatolik yuz berdi.")

# Callback query handler
@dp.callback_query()
async def handle_callback_query(callback_query: types.CallbackQuery):
    """Callback query'larni qayta ishlash"""
    if callback_query.data.startswith("category_"):
        await show_job_details(callback_query)
    else:
        await callback_query.answer("Noma'lum buyruq")

if __name__ == "__main__":
    asyncio.run(main())