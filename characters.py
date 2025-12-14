import asyncio
import aiohttp
import aiosqlite
import json 

DATABASE_NAME = "swapi.db"
BASE_URL = "https://www.swapi.tech/api/people/"

async def get_max_id(session):
    "Запрос для определения кол-ва id персонажей."
    async with session.get(BASE_URL) as response:
        try:
            if response.status == 200:
                data = await response.json()
                return data['total_records']
            else:
                print(f"Ошибка определения max_id {BASE_URL}")
        except Exception as e:
            print(f"Ошибка запроса max_id {BASE_URL}")
            print(e)
            return None

async def fetch_character(session, id):
    "Запрос данных о персонаже по id."
    url = f"{BASE_URL}{id}"
    async with session.get(url) as response:
        try:
            if response.status == 200:
                data = await response.json()
                props = data.get('result', {}).get('properties', {})
                return {
                        'id': id,
                        'birth_year': props.get('birth_year'),
                        'eye_color': props.get('eye_color'),
                        'gender': props.get('gender'),
                        'hair_color': props.get('hair_color'),
                        'homeworld': props.get('homeworld'),
                        'mass': props.get('mass'),
                        'name': props.get('name'),
                        'skin_color': props.get('skin_color')
                    }
            else:
                return None
        except Exception as e:
            print(f"Ошибка запроса данных персонажа {url}")
            print(e)
            return None

async def insert_character(db, character):
    "Вставка персонажа в базу данных."
    columns = ', '.join(character.keys())
    placeholders = ':' + ', :'.join(character.keys())
    sql = f"INSERT OR IGNORE INTO characters ({columns}) VALUES ({placeholders})"
    await db.execute(sql, character)


async def main():
    "Основная функция."
    async with aiohttp.ClientSession() as session: # соеденение с сервером
        max_id = await get_max_id(session)
        
        if max_id is not None:
            async with aiosqlite.connect(DATABASE_NAME) as db: # открыть БД
                for id in range(1, max_id + 1):
                    character = await fetch_character(session, id)

                    if character is not None:
                        await insert_character(db, character)

                await db.commit() 
            print("БД заполнена.")            
        else:
            print("Ошибка определения max_id.")
    

if __name__ == "__main__":
    asyncio.run(main())