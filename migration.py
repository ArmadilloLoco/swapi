import aiosqlite
import asyncio

DATABASE_NAME = "swapi.db"

async def create_table():
    async with aiosqlite.connect(DATABASE_NAME) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS characters (
                id INTEGER PRIMARY KEY,
                birth_year TEXT,
                eye_color TEXT,
                gender TEXT,
                hair_color TEXT,
                homeworld TEXT,
                mass TEXT,
                name TEXT,
                skin_color TEXT
            )
        """)
        await db.commit()
        print("Создана таблица 'characters'")

if __name__ == "__main__":
    asyncio.run(create_table())