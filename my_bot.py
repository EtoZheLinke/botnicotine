import telebot
from telebot import types
import os

TOKEN = '8419435548:AAE4uRQzFpgQ-KG2-RWlk7n21htyXW0OkZ4' 
bot = telebot.TeleBot(TOKEN)

ADMIN_USER_ID = 1002879736

catalog = {
    'POD-системы': {
        'Vaporesso': {
            'products': {
                'VAPORESSO ARMOUR G': {
                    'photo_url': 'vaporesso armour g.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 4000
                },
                'VAPORESSO VIBE NANO PRO': {
                    'photo_url': 'vaporesso vibe nano pro.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 2900
                },
                'VAPORESSO GEN SE': {
                    'photo_url': 'vaporesso gen se.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 4200
                },
                'VAPORESSO XROS 4 NANO': {
                    'photo_url': 'vaporesso xros 4 nano.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 3900
                }
            }
        },
        'Smoant': {
            'products': {
                'Smoant Knight aio': {
                    'photo_url': 'smoant-knight-aio.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 4000
                },
                'Smoant pasito 2': {
                    'photo_url': 'smoant-pasito-2.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 3300
                },
                'Smoant Pasito Pro': {
                    'photo_url': 'smoant-pasito-pro.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 3100
                },
                'Smoant Knight 80': {
                    'photo_url': 'smoant-knight-80.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 4000
                }
            }
        },
        'Geekvape': {
            'products': {
                'Geek Vape Aegis Hero H45 classic (HERO 3)': {
                    'photo_url': 'aegis-hero-h45.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 4000
                },
                'Geekvape Aegis Hero H45 Crystal': {
                    'photo_url': 'geek-vape-h45-aegis-Hero-2-crystal.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 3000
                },
                'Geek Vape B60 (aegis boost 2)': {
                    'photo_url': 'geek-vape-b60.jpg',
                    'description': 'Цвет уточняется в переписке.',
                    'price': 4000
                }
            }
        }
    },

    'Одноразовые устройства': {
    'Waka': {
        'photo_url': 'waka.jpg',
        'description': 'Одноразовые электронные устройства Waka.',
        'products': {
            'WAKA 10000 70 MG AHГЛ': {
                'price': 1400,
                'description': 'Waka 10000 затяжек, 70 MG.',
                'flavors': ['Клюква Виноград', 'Малина Черника', 'Сакура Виноград', 'Темная Вишня', 'Фруктовые конфеты', 'Яблоко Виноград']
            },
            'WAKA 20000 70 MG AHГЛ': {
                'price': 1600,
                'description': 'Waka 20000 затяжек, 70 MG.',
                'flavors': ['Арбуз', 'Арбуз вишня', 'Голубая Малина Ежевика', 'Капучино', 'Киви маракуйя гуава', 'Клубника Арбуз']
            }
        }
    },
        'Arqa': {
            'photo_url': 'arqa.jpg',
            'description': 'Одноразки Arqa – качество и вкус.',
            'products': {
                'ARQA 8000 тяг+подзарядка 50 MG RU': {
                    'price': 1200,
                    'description': 'Arqa 8000 затяжек с подзарядкой, 50 MG.',
                    'flavors': [
                        'Бананово-Вишнёвый',
                        'Вишня',
                        'Кислое яблоко',
                        'Клубничное мороженое',
                        'Лёд из малины и ежевики',
                        'Манго Маракуйя',
                        'Манго Персик',
                        'Мята',
                        'Черника Малина Вишня'
                    ]
                }
            }
        },
        'Brusko': {
            'photo_url': 'brusko.jpg',
            'description': 'Популярные одноразовые устройства Brusko.',
            'products': {
                'BRUSKO x LANAVAPE SPLIT L 5000 RU': {
                    'price': 500,
                    'description': 'Brusko коллаборация с Lanavape, 5000 затяжек.',
                    'flavors': ['Карамельный табак', 'Латте']
                }
            }
        },
        'Elf Bar': {
            'photo_url': 'elfbar.jpg',
            'description': 'Лидер в одноразовых устройствах - Elf Bar.',
            'products': {
                'ELFBAR GH23000 50 MG RU': {
                    'price': 1600,
                    'description': 'Elf Bar 23000 затяжек, 50 MG.',
                    'flavors': [
                        'Ананас слива мата',
                        'Баха сплеш',
                        'Ежевика груша',
                        'Зеленое яблоко',
                        'Киви питайя',
                        'Клубника банан',
                        'Клубника лед',
                        'Лайм грейпфрут лед',
                        'Ледяной арбуз',
                        'Ледяной виноград',
                        'Мята',
                        'Сакура виноград',
                        'Черника малина лед'
                    ]
                },
                'ELFBAR GH33000 50 MG RU': {
                    'price': 1700,
                    'description': 'Elf Bar 33000 затяжек, 50 MG.',
                    'flavors': [
                        'Вишневый Сад',
                        'Вишня Гранат Ананас',
                        'Горная Мата',
                        'Гранатовый Всплеск',
                        'Грейпфрукт Марькуйя Гуава',
                        'Грушевый Лимоняд',
                        'Киви Ананас Персик',
                        'Кислая Клубника Питайя'
                    ]
                }
            }
        },
        'Lost Mary': {
            'photo_url': 'lostmary.jpg',
            'description': 'Новинка от Elf Bar – Lost Mary.',
            'products': {
                'LOST MARY BM16000 50 MG RU': {
                    'price': 1700,
                    'description': 'Lost Mary 16000 затяжек, 50 MG.',
                    'flavors': [
                        'Клубника киви',
                        'Леденец кислая ежевика',
                        'Лимон лайм грейпфрут',
                        'Манго персик арбуз',
                        'Перечная мята',
                        'Чай ягодный микс'
                    ]
                },
                'LOST MARY MIXER 25000 50 MG RU': {
                    'price': 2000,
                    'description': 'Lost Mary Mixer 25000 затяжек, 50 MG.',
                    'flavors': [
                        'Апельсин Клубника',
                        'Арбузные Конфеты',
                        'Вишневые Конфеты',
                        'Вишня Лимон',
                        'Грейпфрут Лимон Лайм',
                        'Зеленый чай с Лимоном и Лаймом',
                        'Клубника Драконий Фрукт'
                    ]
                }
            }
        },
    'Podonki': {
        'photo_url': 'podonki.jpg',
        'description': 'Высококачественные одноразовые Podonki.',
        'products': {
            'Podonki 10000': {
                'price': 1000,
                'description': '10000 затяжек с зарядкой USB-C.',
                'flavors': [
                'Ананасовое кокосом молоко',
                'Вишнево-банановый лед',
                'Киви гуава маракуйя',
                'Клубника кокос',
                'Клубничное мороженое',
                'Ледяное манго'
            ]
            }
        }
    }
},


    'Кальянный табак': {
        'Blackburn': {
            'photo_url': 'blackburn.jpg',
            'description': 'Качественный табак от Blackburn.',
            'flavors': {
                'Кислая клубника (Shock)': {},
                'Кислый лимон (Shock)': {},
                'Кислая дыня (Shock)': {},
                'Кислая груша (Shock)': {},
                'Кислый виноград (Shock)': {},
                'Клубничный пончик (КМТМ)': {},
                'Манго-маракуйя (КМТМ)': {},
                'Тройной ананас (КМТМ)': {},
                'Черничный лимонад (КМТМ)': {},
                'Something Blue (Черника-ежевика)': {},
                'Something Red (Клубника-малина)': {},
                'Something Yellow (Ананас-манго)': {},
                'Something Green (Яблоко-киви)': {}
            },
            'sizes': {
                'Маленькая': {'price': 200, 'weight': '25 гр'},
                'Большая': {'price': 1000, 'weight': '100 гр'}
            }
        },
        'Must Have': {
            'photo_url': 'musthave.jpg',
            'description': 'Премиальный табак Must Have с насыщенными вкусами.',
            'flavors': {
                 'Earl Grey (Эрл Грей)': {},
        'Morocco (Морокко)': {},
        'Alova (Алова)': {},
        'Strawberry (Клубника)': {},
        'Guanapapa (Гуанапала)': {},
        'Peppermint (Перечная мята)': {},
        'Lemon-Lime (Лимон-лайм)': {},
        'Barberry Candy (Барбарисовый леденец)': {},
        'Grapefruit (Грейпфрут)': {},
        'Prosecco (Просекко)': {}
            },
            'sizes': {
                'Маленькая': {'price': 250, 'weight': '25 гр'},
                'Большая': {'price': 1100, 'weight': '100 гр'}
            }
        }
    },
    'Кальянные угли': {
        'Древесный': {
            'photo_url': 'wood_charcoal.jpg',
            'sizes': {
                'Маленькая': {'price': 250, 'count': 18},
                'Большая': {'price': 900, 'count': 96}
            }
        },
        'Кокосовый': {
            'photo_url': 'coconut_charcoal.jpg',
            'sizes': {
                'Маленькая': {'price': 300, 'count': 18},
                'Большая': {'price': 950, 'count': 96}
            }
        }
    }
}

user_carts = {}
user_states = {}

STATE_WAITING_ADDRESS = 'waiting_address'


def open_image_jpg(photo_url):
    if os.path.isfile(photo_url):
        return open(photo_url, 'rb')
    return None


def main_menu_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("POD-системы", callback_data='menu_pod'))
    markup.add(types.InlineKeyboardButton("Одноразовые устройства", callback_data='menu_disposable'))
    markup.add(types.InlineKeyboardButton("Табак для кальяна", callback_data='menu_tobacco'))
    markup.add(types.InlineKeyboardButton("Угли для кальяна", callback_data='menu_coal'))
    markup.add(types.InlineKeyboardButton("Оформить заказ", callback_data='checkout'))
    return markup


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Выберите категорию:", reply_markup=main_menu_markup())


@bot.callback_query_handler(func=lambda call: call.data == 'back_to_main')
def back_to_main(call):
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass
    bot.send_message(call.message.chat.id, "Выберите категорию:", reply_markup=main_menu_markup())
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data == 'menu_pod')
def pod_menu(call):
    markup = types.InlineKeyboardMarkup()
    for company in catalog['POD-системы']:
        markup.add(types.InlineKeyboardButton(company, callback_data=f'pod_company_{company}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass
    bot.send_message(call.message.chat.id, "Выберите компанию POD-систем:", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('pod_company_'))
def pod_products(call):
    company = call.data.split('_')[2]
    products = catalog['POD-системы'][company]['products']
    markup = types.InlineKeyboardMarkup(row_width=1)
    for product in products:
        markup.add(types.InlineKeyboardButton(product, callback_data=f'pod_product_{company}_{product}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='menu_pod'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass
    bot.send_message(call.message.chat.id, f"Товары компании {company}:", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('pod_product_'))
def pod_product_detail(call):
    _, _, company, product = call.data.split('_', 3)
    item = catalog['POD-системы'][company]['products'][product]
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Добавить в корзину", callback_data=f'pod_add_{company}_{product}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data=f'pod_company_{company}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))
    caption = f"{product}\n\n{item['description']}\n\nЦена: {item['price']}₽"
    photo_file = open_image_jpg(item['photo_url'])
    if photo_file:
        try:
            bot.edit_message_media(chat_id=call.message.chat.id, message_id=call.message.message_id,
                                   media=types.InputMediaPhoto(photo_file, caption=caption),
                                   reply_markup=markup)
            photo_file.close()
        except Exception:
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                                  text=caption, reply_markup=markup)
    else:
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text=caption, reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('pod_add_'))
def add_pod_to_cart(call):
    _, _, company, product = call.data.split('_', 3)
    chat_id = call.message.chat.id
    if chat_id not in user_carts:
        user_carts[chat_id] = {}
    cart = user_carts[chat_id]
    key = ('POD-система', company, product)
    cart[key] = cart.get(key, 0) + 1
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Назад", callback_data=f'pod_company_{company}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))
    bot.send_message(chat_id, f"Добавлено в корзину: {product} ({company})", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data == 'menu_disposable')
def disposable_companies(call):
    markup = types.InlineKeyboardMarkup()
    companies = list(catalog['Одноразовые устройства'].keys())
    for idx, company in enumerate(companies):
        markup.add(types.InlineKeyboardButton(company, callback_data=f'disposable_company_{idx}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass

    bot.send_message(call.message.chat.id, "Выберите компанию одноразовых устройств:", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('disposable_company_'))
def disposable_products(call):
    idx = int(call.data.split('_')[2])
    companies = list(catalog['Одноразовые устройства'].keys())
    company = companies[idx]
    products = list(catalog['Одноразовые устройства'][company]['products'].keys())

    markup = types.InlineKeyboardMarkup(row_width=1)
    for p_idx, product in enumerate(products):
        markup.add(types.InlineKeyboardButton(product, callback_data=f'disposable_product_{idx}_{p_idx}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='menu_disposable'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass

    bot.send_message(call.message.chat.id, f"Товары компании {company}:", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('disposable_product_'))
def disposable_product_detail(call):
    parts = call.data.split('_')
    company_idx = int(parts[2])
    product_idx = int(parts[3])
    companies = list(catalog['Одноразовые устройства'].keys())
    company = companies[company_idx]
    products = list(catalog['Одноразовые устройства'][company]['products'].keys())
    product = products[product_idx]
    item = catalog['Одноразовые устройства'][company]['products'][product]

    markup = types.InlineKeyboardMarkup(row_width=2)
    for f_idx, flavor in enumerate(item.get('flavors', [])):
        markup.add(types.InlineKeyboardButton(flavor, callback_data=f'disposable_flavor_{company_idx}_{product_idx}_{f_idx}'))

    markup.add(types.InlineKeyboardButton("Назад", callback_data=f'disposable_company_{company_idx}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    caption = f"{product}\n\n{item['description']}\n\nВыберите вкус:"
    bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=caption, reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('disposable_flavor_'))
def disposable_flavor_selected(call):
    parts = call.data.split('_')
    company_idx, product_idx, flavor_idx = map(int, parts[2:5])
    companies = list(catalog['Одноразовые устройства'].keys())
    company = companies[company_idx]
    products = list(catalog['Одноразовые устройства'][company]['products'].keys())
    product = products[product_idx]
    flavors = catalog['Одноразовые устройства'][company]['products'][product].get('flavors', [])
    flavor = flavors[flavor_idx]

    chat_id = call.message.chat.id

    if chat_id not in user_carts:
        user_carts[chat_id] = {}
    cart = user_carts[chat_id]

    key = ('Одноразовые устройства', company, product, flavor)
    cart[key] = cart.get(key, 0) + 1

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Назад", callback_data=f'disposable_company_{company_idx}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    bot.send_message(chat_id, f"Добавлено в корзину: {product} ({company}), вкус: {flavor}", reply_markup=markup)
    bot.answer_callback_query(call.id)



@bot.callback_query_handler(func=lambda call: call.data == 'menu_tobacco')
def tobacco_companies_menu(call):
    markup = types.InlineKeyboardMarkup()
    companies = list(catalog['Кальянный табак'].keys())
    for idx, company in enumerate(companies):
        markup.add(types.InlineKeyboardButton(company, callback_data=f'tobacco_company_{idx}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass
    bot.send_message(call.message.chat.id, "Выберите компанию табака для кальяна:", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('tobacco_company_'))
def tobacco_flavors(call):
    company_idx = int(call.data.split('_')[-1])
    companies = list(catalog['Кальянный табак'].keys())
    company = companies[company_idx]
    info = catalog['Кальянный табак'][company]

    markup = types.InlineKeyboardMarkup()
    flavors = list(info['flavors'].keys())
    for idx, flavor in enumerate(flavors):
        markup.add(types.InlineKeyboardButton(flavor, callback_data=f'tobacco_flavor_{company_idx}_{idx}'))
    markup.add(types.InlineKeyboardButton("Назад табака", callback_data='menu_tobacco'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    caption = f"{company}\n{info.get('description', '')}"
    try:
        bot.edit_message_media(chat_id=call.message.chat.id, message_id=call.message.message_id,
                               media=types.InputMediaPhoto(open(info['photo_url'], 'rb'), caption=caption),
                               reply_markup=markup)
    except Exception:
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text=caption, reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('tobacco_flavor_'))
def tobacco_sizes(call):
    parts = call.data.split('_')
    company_idx = int(parts[2])
    flavor_idx = int(parts[3])

    companies = list(catalog['Кальянный табак'].keys())
    company = companies[company_idx]
    flavors = list(catalog['Кальянный табак'][company]['flavors'].keys())
    flavor = flavors[flavor_idx]

    info = catalog['Кальянный табак'][company]

    markup = types.InlineKeyboardMarkup()
    for size_name, size_info in info['sizes'].items():
        text = f"{size_name} {size_info['price']}₽ {size_info['weight']}"
        markup.add(types.InlineKeyboardButton(text, callback_data=f'tobacco_add_{company_idx}_{flavor_idx}_{size_name}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data=f'tobacco_company_{company_idx}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass

    bot.send_message(call.message.chat.id, f"Выберите размер упаковки для вкуса {flavor}:", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('tobacco_add_'))
def add_tobacco_to_cart(call):
    parts = call.data.split('_')
    company_idx, flavor_idx, size = int(parts[2]), int(parts[3]), parts[4]

    companies = list(catalog['Кальянный табак'].keys())
    company = companies[company_idx]
    flavors = list(catalog['Кальянный табак'][company]['flavors'].keys())
    flavor = flavors[flavor_idx]

    chat_id = call.message.chat.id
    if chat_id not in user_carts:
        user_carts[chat_id] = {}
    cart = user_carts[chat_id]
    key = ('Кальянный табак', company, flavor, size)
    cart[key] = cart.get(key, 0) + 1

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Назад", callback_data=f'tobacco_company_{company_idx}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    bot.send_message(chat_id, f"Добавлено в корзину: {flavor} ({company}), размер: {size}", reply_markup=markup)
    bot.answer_callback_query(call.id)




@bot.callback_query_handler(func=lambda call: call.data == 'menu_coal')
def coal_types_menu(call):
    markup = types.InlineKeyboardMarkup()
    for coal_type in catalog['Кальянные угли']:
        markup.add(types.InlineKeyboardButton(coal_type, callback_data=f'coal_type_{coal_type}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass
    bot.send_message(call.message.chat.id, "Выберите тип угля:", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('coal_type_'))
def coal_sizes(call):
    coal_type = call.data.split('_', 2)[2]
    info = catalog['Кальянные угли'][coal_type]
    markup = types.InlineKeyboardMarkup()
    for size_name, size_info in info['sizes'].items():
        count = size_info.get('count', '')
        text = f"{size_name} {size_info['price']}₽ {count} шт."
        markup.add(types.InlineKeyboardButton(text, callback_data=f'coal_add_{coal_type}_{size_name}'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='menu_coal'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))
    photo_path = info.get('photo_url')
    try:
        if photo_path and os.path.isfile(photo_path):
            with open(photo_path, 'rb') as photo:
                bot.edit_message_media(chat_id=call.message.chat.id, message_id=call.message.message_id,
                                       media=types.InputMediaPhoto(photo, caption=f"Уголь {coal_type}"),
                                       reply_markup=markup)
        else:
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                                  text=f"Уголь {coal_type}",
                                  reply_markup=markup)
    except Exception:
        bot.send_message(call.message.chat.id, f"Уголь {coal_type}", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith('coal_add_'))
def add_coal_to_cart(call):
    parts = call.data.split('_')
    if len(parts) == 4:
        _, _, coal_type, size = parts
    else:
        bot.answer_callback_query(call.id, "Ошибка в данных", show_alert=True)
        return

    chat_id = call.message.chat.id
    if chat_id not in user_carts:
        user_carts[chat_id] = {}

    cart = user_carts[chat_id]
    key = ('Кальянные угли', coal_type, size)
    cart[key] = cart.get(key, 0) + 1

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Назад", callback_data='menu_coal'))
    markup.add(types.InlineKeyboardButton("Назад", callback_data='back_to_main'))

    bot.send_message(chat_id, f"Добавлено в корзину: уголь {coal_type} ({size})", reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data == 'checkout')
def checkout_callback(call):
    bot.answer_callback_query(call.id)
    checkout(call.message)

@bot.message_handler(commands=['checkout'])
def checkout_command(message):
    checkout(message)

def checkout(message):
    chat_id = message.chat.id
    cart = user_carts.get(chat_id)
    if not cart or len(cart) == 0:
        bot.send_message(chat_id, "Корзина пуста, добавьте товары перед оформлением.")
        return
    bot.send_message(chat_id, "Пожалуйста, введите адрес доставки:")
    user_states[chat_id] = {'state': STATE_WAITING_ADDRESS}

@bot.message_handler(func=lambda message: user_states.get(message.chat.id, {}).get('state') == STATE_WAITING_ADDRESS)
def address_received(message):
    chat_id = message.chat.id
    address = message.text
    cart = user_carts.get(chat_id, {})

    if not cart:
        bot.send_message(chat_id, "Корзина пуста, начните с выбора товаров.")
        user_states[chat_id] = {}
        return

    text = "Ваш заказ:\n"
    total = 0

    for key, qty in cart.items():
        category = key[0]

        if category == 'POD-система' and len(key) == 3:
            _, company, product_name = key
            price = catalog['POD-системы'][company]['products'][product_name]['price']
            item_name = f"{product_name} ({company})"

        elif category == 'Кальянный табак' and len(key) == 4:
            _, company, flavor, size = key
            price = catalog['Кальянный табак'][company]['sizes'][size]['price']
            item_name = f"{flavor} ({company}, {size})"

        elif category == 'Кальянные угли' and len(key) == 3:
            _, coal_type, size = key
            if coal_type in catalog['Кальянные угли']:
                price = catalog['Кальянные угли'][coal_type]['sizes'][size]['price']
                item_name = f"Уголь {coal_type} ({size})"
            else:
                price = 0
                item_name = f"Неизвестный уголь ({coal_type})"

        elif category == 'Одноразовые устройства' and len(key) == 4:
            _, company, product_name, flavor = key
            price = catalog['Одноразовые устройства'][company]['products'][product_name]['price']
            item_name = f"{product_name} ({company}), вкус: {flavor}"

        else:
            price = 0
            item_name = "Неизвестный товар"

        text += f"{item_name} - {qty} шт. x {price}₽ = {qty * price}₽\n"
        total += qty * price

    text += f"Итого: {total}₽\n"
    text += f"Адрес доставки: {address}\n"

    username = message.from_user.username
    user_info = f"Username: @{username}" if username else "Username не указан"

    full_text = f"Новый заказ от пользователя {user_info}:\n\n{text}"

    bot.send_message(ADMIN_USER_ID, full_text)
    bot.send_message(chat_id, "Спасибо за заказ! Мы свяжемся с вами для уточнения деталей.")

    user_carts[chat_id] = {}
    user_states[chat_id] = {}


bot.polling()
