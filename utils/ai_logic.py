import g4f
import asyncio

async def get_ai_answer(user_message: str) -> str:
    try:
        # Добавляем ограничение по времени, чтобы бот не вис вечно
        response = await asyncio.wait_for(
            g4f.ChatCompletion.create_async(
                model=g4f.models.gpt_35_turbo,
                messages=[{"role": "user", "content": user_message}],
            ),
            timeout=10.0 # Ждем максимум 10 секунд
        )
        return response
    except Exception as e:
        print(f"Ошибка в ai_logic: {e}")
        return "Я сейчас немного занят дегустацией виртуальных бургеров, спроси чуть позже! 🍔"