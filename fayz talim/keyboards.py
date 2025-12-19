from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

Oqituvchilar = InlineKeyboardBuilder()
Oqituvchilar.row(InlineKeyboardButton(text = "Oqituvchilar", url = "https://www.google.com/imgres?q=safaraliyev%20sardor&imgurl=https%3A%2F%2Fmedia.licdn.com%2Fdms%2Fimage%2Fv2%2FD4D03AQHH_X6sG0t20g%2Fprofile-displayphoto-shrink_200_200%2FB4DZZHnNdtH4Ak-%2F0%2F1744958184785%3Fe%3D2147483647%26v%3Dbeta%26t%3D_8z-9vjNTygPivl_0S4jn9k47e6k3VoO63vNBz6crvo&imgrefurl=https%3A%2F%2Fuz.linkedin.com%2Fin%2Fsardor-safaraliyev&docid=7G705UQDQ58eFM&tbnid=TjaZA_7BHIE0dM&vet=12ahUKEwipkOqau5qRAxV-FBAIHY2ZF4kQM3oECBUQAA..i&w=200&h=200&hcb=2&ved=2ahUKEwipkOqau5qRAxV-FBAIHY2ZF4kQM3oECBUQAA"))

Kurslar = InlineKeyboardBuilder()
Kurslar.row(InlineKeyboardButton(text = "IT"))

Instagram = InlineKeyboardBuilder()
Instagram.row(InlineKeyboardButton(text = "Instagram", url = "https://www.instagram.com/fayz_talim?igsh=dHFvamN2MzR0ZHpp"))

Admin = InlineKeyboardBuilder()
Admin.row(InlineKeyboardButton(text = "Admin", url = "https://t.me/@Fayz_talim_3"))


a = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Oqituvchilar"), KeyboardButton(text = "Kurslar"), KeyboardButton(text = "Instagram"), KeyboardButton(text = "Admin")]
    ]
)
b = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "IT")],
        [KeyboardButton(text = "Back")]
    ]
)

c = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Bekkend")],
        [KeyboardButton(text="Fronted")],
        [KeyboardButton(text = "Back")]
    ]
)

def create_navigation_keyboard(current_index, total):
    buttons = []
    button = InlineKeyboardButton(text="👍 Like", callback_data="like")
    button2 = InlineKeyboardButton(text="👎 Dislike", callback_data="dislike")
    button3 = InlineKeyboardButton(text="🔙 back", callback_data="back2")

    if current_index > 0:
        buttons.append(InlineKeyboardButton(text="⬅️ Oldingi", callback_data=f"prev_{current_index}"))
    if current_index < total - 1:
        buttons.append(InlineKeyboardButton(text="Keyingi ➡️", callback_data=f"next_{current_index}"))
    return InlineKeyboardMarkup(inline_keyboard=[[button, button2],
                                                 buttons,
                                                 [button3]])