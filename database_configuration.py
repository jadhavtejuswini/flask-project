import sqlite3

con=sqlite3.connect("miniproject.db")
c=con.cursor()

c.execute("create table student(id INTEGER PRIMARY KEY AUTOINCREMENT, Fullname VARCHAR(100), EmailId VARCHAR(50),Password Varchar(50),Contact VARCHAR(12))")
c.execute("insert into student(Fullname,EmailId,Password,Contact) values(?,?,?,?)",('ABC','abc@gmail.com','1234','986755323'))
con.commit()
con.close()