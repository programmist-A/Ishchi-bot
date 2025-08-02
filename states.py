from aiogram.fsm.state import State, StatesGroup

class UserStates(StatesGroup):
    user_full_name = State()
    user_age = State()
    user_job = State()
    user_skills = State()  # Yangi holat qo'shildi
    user_statement = State()
    user_passport = State()
    user_phone = State()
    search_query = State()  # Qidiruv uchun yangi holat