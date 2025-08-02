from aiogram import Bot, types
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from states import UserStates
from main import jobs
import re

def validate_age(age_text: str) -> tuple[bool, int, str]:
    """
    Yoshni tekshirish va validatsiya qilish
    Returns: (is_valid, age, error_message)
    """
    try:
        # Faqat raqamlar va bo'shliqlarni olib tashlash
        age_text = age_text.strip()
        
        # Raqam emas bo'lsa
        if not age_text.isdigit():
            return False, 0, "❌ Yosh faqat raqam bilan kiriting (masalan: 25)"
        
        age = int(age_text)
        
        # Yosh chegaralari
        if age < 16:
            return False, 0, "❌ Yosh juda kichik. Kamida 16 yosh bo'lishingiz kerak."
        elif age < 18:
            return False, 0, "❌ Ishga ariza topshirish uchun 18 yoshdan oshgan bo'lishingiz kerak."
        elif age > 70:
            return False, 0, "❌ Yosh juda katta. 70 yoshdan oshgan bo'lishingiz mumkin emas."
        
        return True, age, ""
        
    except ValueError:
        return False, 0, "❌ Yoshni to'g'ri kiriting (masalan: 25)"

def validate_full_name(name: str) -> tuple[bool, str, str]:
    """
    Ism va familiyani tekshirish
    Returns: (is_valid, cleaned_name, error_message)
    """
    name = name.strip()
    
    # Bo'sh bo'lsa
    if not name:
        return False, "", "❌ Ism va familiyani kiriting"
    
    # Juda qisqa bo'lsa
    if len(name) < 3:
        return False, "", "❌ Ism va familiya juda qisqa"
    
    # Juda uzun bo'lsa
    if len(name) > 50:
        return False, "", "❌ Ism va familiya juda uzun"
    
    # Faqat harflar, raqamlar va bo'shliqlar bo'lishi kerak
    if not re.match(r'^[a-zA-Zа-яА-Я\s]+$', name):
        return False, "", "❌ Ism va familiyada faqat harflar bo'lishi kerak"
    
    # Har bir so'zda kamida 2 harf bo'lishi kerak
    words = name.split()
    if len(words) < 2:
        return False, "", "❌ Ism va familiyani to'liq kiriting"
    
    for word in words:
        if len(word) < 2:
            return False, "", "❌ Har bir so'zda kamida 2 harf bo'lishi kerak"
    
    return True, name.title(), ""

async def start_answer(message: Message, bot: Bot, state: FSMContext):
    await message.answer(
        f"👋 <b>Botga xush kelibsiz, {message.from_user.first_name}!</b>\n\n"
        "🏢 Bu botda siz Texnologiya va IT sohasidagi ishlarga ariza topshirishingiz mumkin.\n\n"
        "📋 <b>Mavjud buyruqlar:</b>\n"
        "• /ishlar - Mavjud ish o'rinlari\n"
        "• /qidiruv - Ish o'rinlarini qidirish\n"
        "• /statistika - Ish o'rinlari statistikasi\n"
        "• /remote - Uzoq masofadan ishlash\n"
        "• /ariza - Ishga ariza topshirish\n"
        "• /help - Yordam ma'lumotlari\n\n"
        "🚀 Ariza topshirish uchun /ariza buyrug'ini yuboring."
    )
    await state.clear()

async def ariza_command(message: Message, state: FSMContext):
    await message.answer(
        "📝 <b>Ishga ariza topshirish</b>\n\n"
        "Ism va familyangizni kiriting (masalan, Behruz Rahimov):"
    )
    await state.set_state(UserStates.user_full_name)

async def help_answer(message: Message):
    username = f'<a href="tg://user?id=6470924459">@behruzbek_75</a>'
    await message.answer(
        "ℹ️ <b>Yordam ma'lumotlari</b>\n\n"
        "Bu bot yordamida IT sohasidagi ishlarga ariza topshirishingiz mumkin.\n\n"
        "📋 <b>Qanday ishlaydi:</b>\n"
        "1. /ishlar - Mavjud ishlarni ko'ring\n"
        "2. /ariza - Ariza topshirishni boshlang\n"
        "3. Ma'lumotlaringizni kiriting\n"
        "4. Ko'nikmalaringiz tahlil qilinadi\n"
        "5. Ma'qullansa, admin bilan bog'laning\n\n"
        f"❓ Yordam kerak bo'lsa, {username} ga murojaat qiling.", 
        parse_mode="HTML"
    )

async def process_full_name(message: Message, state: FSMContext):
    # Ism va familiyani tekshirish
    is_valid, cleaned_name, error_msg = validate_full_name(message.text)
    
    if not is_valid:
        await message.answer(error_msg)
        return
    
    await state.update_data(user_full_name=cleaned_name)
    await message.answer(
        f"✅ <b>{cleaned_name}</b> - ismingiz qabul qilindi!\n\n"
        "Yoshingizni kiriting (raqam bilan, masalan, 25):"
    )
    await state.set_state(UserStates.user_age)

async def process_age(message: Message, state: FSMContext):
    # Yoshni tekshirish
    is_valid, age, error_msg = validate_age(message.text)
    
    if not is_valid:
        await message.answer(error_msg)
        return
    
    await state.update_data(user_age=age)
    
    try:
        jobs_list = await jobs()
        
        # Ish o'rinlarini chiroyli ko'rsatish
        job_text = ""
        for i, job in enumerate(jobs_list, 1):
            job_text += f"{i}. <b>{job['name']}</b>\n"
            job_text += f"   💰 {job['salary_range']}\n"
            job_text += f"   📍 {job['category']}\n"
            job_text += f"   👥 {job['experience_level']}\n"
            job_text += f"   🏠 {'Uzoq masofadan' if job['remote_work'] else 'Ofisda'}\n\n"
        
        await message.answer(
            f"✅ <b>Yoshingiz: {age} yosh</b>\n\n"
            f"🏢 <b>Mavjud ish o'rinlari:</b>\n\n{job_text}"
            "Tanlagan ishingizni raqam bilan yuboring (masalan, 1):"
        )
        await state.set_state(UserStates.user_job)
        
    except Exception as e:
        await message.answer(
            "❌ Ish o'rinlari yuklanayotganda xatolik yuz berdi.\n"
            "Iltimos, keyinroq urinib ko'ring yoki /ariza buyrug'ini qayta ishlating."
        )
        await state.clear()

async def process_job(message: Message, state: FSMContext):
    try:
        # Raqam emas bo'lsa
        if not message.text.strip().isdigit():
            await message.answer(
                "❌ Iltimos, ish raqamini raqam bilan kiriting (masalan, 1)."
            )
            return
        
        job_index = int(message.text.strip()) - 1
        jobs_list = await jobs()
        
        if 0 <= job_index < len(jobs_list):
            selected_job = jobs_list[job_index]
            await state.update_data(
                user_job=selected_job["name"], 
                job_requirements=selected_job["requirements"],
                job_category=selected_job["category"],
                job_salary=selected_job["salary_range"]
            )
            
            # Talablar ro'yxatini chiroyli ko'rsatish
            requirements_text = "\n".join([f"• {req}" for req in selected_job["requirements"]])
            
            # Qo'shimcha bilimlar
            preferred_skills = ""
            if "preferred_skills" in selected_job and selected_job["preferred_skills"]:
                preferred_skills = "\n\n💡 <b>Qo'shimcha bilimlar:</b>\n"
                preferred_skills += "\n".join([f"• {skill}" for skill in selected_job["preferred_skills"]])
            
            await message.answer(
                f"✅ <b>{selected_job['name']}</b> tanlandi!\n\n"
                f"📊 <b>Ish ma'lumotlari:</b>\n"
                f"• Kategoriya: {selected_job['category']}\n"
                f"• Tajriba: {selected_job['experience_level']}\n"
                f"• Maosh: {selected_job['salary_range']}\n"
                f"• Uzoq masofadan: {'Ha' if selected_job['remote_work'] else 'Yo\'q'}\n\n"
                f"📋 <b>Talablar:</b>\n{requirements_text}{preferred_skills}\n\n"
                "💼 O'z tajribangiz va ko'nikmalaringizni yozing (masalan, '2 yil Python, Django bilaman'):"
            )
            await state.set_state(UserStates.user_skills)
        else:
            await message.answer(
                f"❌ Noto'g'ri raqam kiritdingiz: {message.text}\n\n"
                f"Iltimos, 1 dan {len(jobs_list)} gacha bo'lgan raqamni kiriting."
            )
    except Exception as e:
        await message.answer(
            "❌ Xatolik yuz berdi. Iltimos, keyinroq urinib ko'ring yoki /ariza buyrug'ini qayta ishlating."
        )
        await state.clear()