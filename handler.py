@router.message(FoodChoice.waiting_for_food_name)
async def food_chosen(message: types.Message, state: FSMContext):
    answer = message.text.lower()
    
    if "бургер" in answer:
        await message.answer("Хммм, бургер — отличная еда! 🍔")
    elif "спагетти" in answer or "спагети" in answer:
        await message.answer("Хммм, мне не нравятся спагетти, но всё же это хорошее блюдо. 🍝")
    else:
        # ИСПРАВЛЕНО: убрана лишняя точка перед {message.text}
        await message.answer(f"О, {message.text}? Интересный выбор! 🌭")
    
    await state.clear()

@router.message()
async def handle_ai_request(message: types.Message):
    if message.text:
        await message.bot.send_chat_action(chat_id=message.chat.id, action="typing")
        try:
            # Пытаемся получить ответ от ИИ
            ai_response = await get_ai_answer(message.text)
            
            # Если ответ пустой или слишком короткий (ошибка), даем свой вариант
            if not ai_response or len(ai_response) < 2:
                await message.reply("Я задумался над твоим вопросом... 🤔 Попробуй спросить что-то другое!")
            else:
                await message.reply(ai_response)
                
        except Exception as e:
            print(f"Ошибка ИИ: {e}")
            await message.answer("Мой электронный мозг взял перерыв на обед. Скоро вернусь! 🤖")