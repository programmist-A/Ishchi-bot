import os
import logging
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv
from aiogram import Bot
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states import UserStates

# Logging sozlash
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# .env faylidan sozlamalarni yuklash
load_dotenv()
AZURE_ENDPOINT = "https://models.github.ai/inference"
AZURE_TOKEN = os.getenv("GITHUB_TOKEN")  # Azure AI tokeni
MODEL = "openai/gpt-4.1"
BOT_TOKEN = "8075262148:AAFFDH4GTeKvGPW3TnAvZKm36nUtyxxBRX0"  # Telegram bot tokeni
ADMIN_ID = 6470924459  # Admin Telegram ID (@behruzbek_75)

# Azure AI mijozini sozlash
client = None
try:
    if AZURE_TOKEN:
        client = ChatCompletionsClient(
            endpoint=AZURE_ENDPOINT,
            credential=AzureKeyCredential(AZURE_TOKEN),
        )
        logger.info("Azure AI client muvaffaqiyatli yaratildi")
    else:
        logger.warning("Azure AI token topilmadi, fallback rejimda ishlaydi")
except Exception as e:
    logger.error(f"Azure AI client yaratishda xatolik: {e}")

# Telegram botni sozlash
bot = Bot(token=BOT_TOKEN)

def analyze_skills_manual(user_skills: str, job_requirements: list) -> str:
    """
    AI mavjud bo'lmaganda qo'lda tahlil qilish
    """
    user_skills_lower = user_skills.lower()
    requirements_lower = [req.lower() for req in job_requirements]
    
    # Asosiy texnologiyalarni aniqlash
    tech_keywords = {
        'python': ['python', 'django', 'flask', 'fastapi', 'pandas', 'numpy'],
        'javascript': ['javascript', 'js', 'react', 'vue', 'angular', 'node.js'],
        'java': ['java', 'spring', 'android', 'kotlin'],
        'php': ['php', 'laravel', 'wordpress'],
        'mobile': ['flutter', 'react native', 'android', 'ios', 'swift'],
        'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'redis'],
        'devops': ['docker', 'kubernetes', 'aws', 'azure', 'jenkins'],
        'design': ['figma', 'photoshop', 'illustrator', 'ui/ux', 'design'],
        'testing': ['selenium', 'cypress', 'junit', 'testing', 'qa'],
        'ai': ['ai', 'machine learning', 'tensorflow', 'pytorch', 'nlp']
    }
    
    matched_skills = []
    for category, keywords in tech_keywords.items():
        for keyword in keywords:
            if keyword in user_skills_lower:
                matched_skills.append(category)
                break
    
    # Talablar bilan taqqoslash
    matched_requirements = 0
    for req in requirements_lower:
        for keyword in tech_keywords.values():
            for tech in keyword:
                if tech in req and any(tech in skill for skill in matched_skills):
                    matched_requirements += 1
                    break
    
    # Natija hisoblash
    total_requirements = len(requirements_lower)
    match_percentage = (matched_requirements / total_requirements) * 100 if total_requirements > 0 else 0
    
    if match_percentage >= 60:
        return f"✅ MA'QULLANDI\n\nSizning ko'nikmalaringiz ish talablariga {match_percentage:.0f}% mos keladi.\n\nMatched skills: {', '.join(set(matched_skills))}"
    else:
        return f"❌ Uzur, bizga ko'proq konikmaga ega odam kerak\n\nSizning ko'nikmalaringiz ish talablariga {match_percentage:.0f}% mos keladi.\n\nYetishmayotgan ko'nikmalar: {', '.join(set(matched_skills))}"

async def analyze_skills(message: Message, state: FSMContext):
    """
    Foydalanuvchi ko'nikmalarini ish talablari bilan taqqoslaydi va tahlil qaytaradi.
    Agar ma'qullansa, qolgan ma'lumotlarni so'raydi va admin ga xabar yuboradi.
    """
    try:
        user_skills = message.text.strip()
        data = await state.get_data()
        
        # Ma'lumotlarni tekshirish
        if not data.get("user_job") or not data.get("job_requirements"):
            await message.answer(
                "❌ Xatolik: Ish ma'lumotlari topilmadi.\n"
                "Iltimos, /ariza buyrug'ini qayta ishlating."
            )
            await state.clear()
            return
        
        job_name = data["user_job"]
        requirements = data["job_requirements"]
        full_name = data["user_full_name"]
        
        # Ko'nikmalar juda qisqa bo'lsa
        if len(user_skills) < 10:
            await message.answer(
                "❌ Ko'nikmalaringiz juda qisqa.\n\n"
                "Iltimos, batafsil yozing (masalan: '2 yil Python, Django, PostgreSQL bilan ishlaganman. "
                "Web ilovalar yaratish, API integratsiyasi, ma'lumotlar bazasi bilan ishlash tajribam bor')"
            )
            return
        
        await message.answer("🔍 Ko'nikmalaringiz tahlil qilinmoqda...")
        
        analysis = ""
        
        # AI mavjud bo'lsa, undan foydalanish
        if client:
            try:
                requirements_text = ", ".join(requirements)
                
                prompt = f"""
                Ish nomi: {job_name}
                Ish talablari: {requirements_text}
                Foydalanuvchi ma'lumotlari: {user_skills}
                
                Foydalanuvchining ma'lumotlari ish talablariga qanchalik mos kelishini tahlil qiling.
                Faqat qisqacha tushuntirish bering va yetishmayotgan ko'nikmalarni alohida ro'yxat sifatida ko'rsating.
                Foizda moslik darajasini hisoblamang.
                Agar foydalanuvchi talablarning aksariyatiga mos kelsa, "MA'QULLANDI" so'zini qaytaring, aks holda "Uzur Bizga ko'proq konikmaga ega odam kerak" so'zini qaytaring.
                Javob o'zbek tilida, qisqa va aniq bo'lsin.
                """
                
                response = client.complete(
                    messages=[
                        SystemMessage(content="Siz professional HR mutaxassisisiz va foydalanuvchi ma'lumotlarini ish talablari bilan taqqoslaysiz."),
                        UserMessage(content=prompt),
                    ],
                    temperature=0.7,
                    top_p=1,
                    model=MODEL
                )
                analysis = response.choices[0].message.content
                
            except Exception as e:
                logger.error(f"AI tahlilida xatolik: {e}")
                analysis = analyze_skills_manual(user_skills, requirements)
        else:
            # AI mavjud bo'lmaganda qo'lda tahlil
            analysis = analyze_skills_manual(user_skills, requirements)
        
        await message.answer(f"📊 <b>Tahlil natijasi:</b>\n\n{analysis}")
        
        # Ma'qullash holatini tekshirish
        if "MA'QULLANDI" in analysis or "✅" in analysis:
            await message.answer(
                "🎉 <b>Siz ma'qullandingiz!</b>\n\n"
                "Iltimos, qo'shimcha ma'lumotlaringizni yuboring.\n"
                "Ariza matnini yozing (masalan, nima uchun bu ishni xohlaysiz, qanday foydali bo'lishingiz mumkin):"
            )
            await state.set_state(UserStates.user_statement)
        else:
            await message.answer(
                "😔 <b>Afsus, sizning ma'lumotlaringiz ushbu ish uchun yetarli emas.</b>\n\n"
                "💡 Maslahatlar:\n"
                "• Ko'proq tajriba orttiring\n"
                "• Yangi texnologiyalarni o'rganing\n"
                "• Portfolio yarating\n"
                "• Boshqa ishlarni ko'ring: /ishlar\n\n"
                "🔄 Yana ariza topshirish uchun /ariza buyrug'ini yuboring."
            )
            await state.clear()
            
    except Exception as e:
        logger.error(f"Tahlil qilishda xatolik: {e}")
        await message.answer(
            "❌ Tahlil qilishda xatolik yuz berdi.\n"
            "Iltimos, keyinroq urinib ko'ring yoki /ariza buyrug'ini qayta ishlating."
        )
        await state.clear()

async def process_statement(message: Message, state: FSMContext):
    """Foydalanuvchi ariza matnini qayta ishlash."""
    statement = message.text.strip()
    
    # Ariza matni juda qisqa bo'lsa
    if len(statement) < 20:
        await message.answer(
            "❌ Ariza matni juda qisqa.\n\n"
            "Iltimos, batafsil yozing (kamida 20 ta belgi).\n"
            "Masalan: 'Men bu ishni xohlayman chunki...'"
        )
        return
    
    await state.update_data(user_statement=statement)
    await message.answer(
        "✅ Ariza matni qabul qilindi!\n\n"
        "Pasport ma'lumotlaringizni yuboring (masalan, AA1234567):"
    )
    await state.set_state(UserStates.user_passport)

async def process_passport(message: Message, state: FSMContext):
    """Foydalanuvchi pasport ma'lumotlarini qayta ishlash."""
    passport = message.text.strip().upper()
    
    # Pasport formatini tekshirish
    if not passport or len(passport) < 5:
        await message.answer(
            "❌ Pasport ma'lumotlari noto'g'ri.\n\n"
            "Iltimos, to'g'ri formatda kiriting (masalan, AA1234567)."
        )
        return
    
    await state.update_data(user_passport=passport)
    await message.answer(
        "✅ Pasport ma'lumotlari qabul qilindi!\n\n"
        "Telefon raqamingizni yuboring (masalan, +998901234567):"
    )
    await state.set_state(UserStates.user_phone)

async def process_phone(message: Message, state: FSMContext):
    """Foydalanuvchi telefon raqamini qayta ishlash va admin ga xabar yuborish."""
    phone = message.text.strip()
    
    # Telefon raqamini tekshirish
    if not phone or len(phone) < 10:
        await message.answer(
            "❌ Telefon raqami noto'g'ri.\n\n"
            "Iltimos, to'g'ri formatda kiriting (masalan, +998901234567)."
        )
        return
    
    try:
        data = await state.get_data()
        full_name = data["user_full_name"]
        job_name = data["user_job"]
        statement = data["user_statement"]
        passport = data["user_passport"]
        user_age = data.get("user_age", "N/A")
        
        # Admin ga xabar yuborish
        admin_message = (
            f"🎉 <b>Yangi ariza qabul qilindi!</b>\n\n"
            f"👤 <b>Foydalanuvchi ma'lumotlari:</b>\n"
            f"• Ism: {full_name}\n"
            f"• Yosh: {user_age} yosh\n"
            f"• Ish: {job_name}\n"
            f"• Pasport: {passport}\n"
            f"• Telefon: {phone}\n\n"
            f"📝 <b>Ariza matni:</b>\n{statement}\n\n"
            f"📅 Vaqt: {message.date.strftime('%Y-%m-%d %H:%M')}"
        )
        
        await bot.send_message(chat_id=ADMIN_ID, text=admin_message, parse_mode="HTML")
        
        await message.answer(
            f"🎉 <b>Tabriklaymiz, {full_name}!</b>\n\n"
            f"✅ Arizangiz muvaffaqiyatli qabul qilindi!\n\n"
            f"📞 Keyingi qadamlar uchun admin bilan bog'laning:\n"
            f'<a href="tg://user?id={ADMIN_ID}">@behruzbek_75</a>\n\n'
            f"📋 <b>Ariza ma'lumotlari:</b>\n"
            f"• Ish: {job_name}\n"
            f"• Pasport: {passport}\n"
            f"• Telefon: {phone}\n\n"
            f"⏰ Admin tez orada siz bilan bog'lanadi.",
            parse_mode="HTML"
        )
        
    except Exception as e:
        logger.error(f"Admin ga xabar yuborishda xatolik: {e}")
        await message.answer(
            f"✅ <b>Arizangiz qabul qilindi!</b>\n\n"
            f"❌ Admin ga xabar yuborishda xatolik yuz berdi.\n\n"
            f"📞 Iltimos, keyingi qadamlar uchun o'zingiz @behruzbek_75 bilan bog'laning."
        )
    
    await state.clear()