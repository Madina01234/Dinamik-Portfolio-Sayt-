import sqlite3

connection = sqlite3.connect("portfolio.db")
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS profile(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    profession TEXT,
    about TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS projects(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    description TEXT
)
""")


cursor.execute("DELETE FROM profile")
cursor.execute("DELETE FROM projects")


cursor.execute("""
INSERT INTO profile(name, profession, about)
VALUES (?, ?, ?)
""", (
    "Mədinə Nasırova",
    "Maliyyə tələbəsi",
    "Mən Maliyyə ixtisası üzrə təhsil alan UNEC tələbəyəm və dərslərimdə yüksək nəticələr əldə etməyə çalışıram. Gələcəkdə peşəkar maliyyə mütəxəssisi olmaq üçün öz üzərimdə daim işləyirəm və ixtisasımla bağlı yeni biliklər öyrənməyi sevirəm. Bununla yanaşı, proqramlaşdırma kimi digər sahələrə də böyük maraq göstərirəm və yeni texnologiyalar öyrənməyə çalışıram. İnanıram ki, müxtəlif sahələrdə bilik sahibi olmaq şəxsi və peşəkar inkişaf üçün çox önəmlidir."
))


projects = [
    ("Portfolio Website", "Personal portfolio created using HTML and CSS."),
    ("Student Management", "Flask application with SQLite database."),
    ("RPG Hero System", "Hero management system using Flask and SQLite.")
]

cursor.executemany("""
INSERT INTO projects(title, description)
VALUES (?, ?)
""", projects)

connection.commit()
connection.close()