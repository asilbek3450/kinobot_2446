from aiogram.fsm.state import StatesGroup, State


class AddKinoState(StatesGroup):
    nomi = State()
    kategoriya = State()
    code = State()
    file_id = State()
    til = State()
    davlat = State()
    yil = State()
    tasdiqlash = State()


class DeleteKinoState(StatesGroup):
    kino_id = State()

class AddCategoryState(StatesGroup):
    nomi = State()
    
    