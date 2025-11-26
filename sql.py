import pymysql

conn=pymysql.connect(
    host='localhost',
    user='root',
    password='luminar',
    database='september',
)

cursor=conn.cursor()

# sql="create table employee1(id int primary key,name varchar(20))"

# sql="insert into employee1 values(1,'arun')"
# sql="insert into employee1 values(2,'amal')"
# sql="insert into employee1 values(3,'anju')"

sql="select * from employee1"
cursor.execute(sql)

# row=cursor.fetchall()
# # print(row)  

# for i in row:
#     print(i[0],i[1])

# row=cursor.fetchone()
# print(row[0],row[1])

print("Using fetchmany")
row=cursor.fetchmany(2)
for i in row:
    print(i[0],i[1])
conn.commit()
conn.close()
