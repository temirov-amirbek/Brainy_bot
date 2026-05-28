from aiogram.fsm.state import State, StatesGroup


class UserStates(StatesGroup):
    choosing_language = State()
    main_menu = State()
    ai_chat = State()
    uploading_image = State()
    uploading_pdf = State()
    asking_pdf = State()
