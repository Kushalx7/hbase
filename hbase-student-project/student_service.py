import csv
from connection import get_connection

TABLE_NAME = "students"


def get_table():
    connection = get_connection()
    return connection, connection.table(TABLE_NAME)


def add_student(student_id, name, age, department, course, marks):
    connection, table = get_table()

    table.put(student_id.encode(), {
        b"personal:name": name.encode(),
        b"personal:age": age.encode(),
        b"academic:department": department.encode(),
        b"academic:course": course.encode(),
        b"academic:marks": marks.encode()
    })

    connection.close()


def view_student(student_id):
    connection, table = get_table()
    row = table.row(student_id.encode())
    connection.close()

    if not row:
        return None

    return {
        key.decode(): value.decode()
        for key, value in row.items()
    }


def view_all_students():
    connection, table = get_table()
    students = []

    for key, data in table.scan():
        student = {"student_id": key.decode()}

        for column, value in data.items():
            student[column.decode()] = value.decode()

        students.append(student)

    connection.close()
    return students


def update_marks(student_id, marks):
    connection, table = get_table()

    table.put(student_id.encode(), {
        b"academic:marks": marks.encode()
    })

    connection.close()


def delete_student(student_id):
    connection, table = get_table()
    table.delete(student_id.encode())
    connection.close()


def batch_insert_students():
    connection, table = get_table()

    students = [
        ("S001", "Aayush", "22", "IT", "Big Data", "85"),
        ("S002", "Ram", "21", "CS", "Database", "78"),
        ("S003", "Sita", "22", "IT", "Python", "91"),
        ("S004", "Hari", "23", "BCA", "Networking", "74"),
        ("S005", "Nisha", "20", "CS", "AI", "88")
    ]

    with table.batch() as batch:
        for sid, name, age, dept, course, marks in students:
            batch.put(sid.encode(), {
                b"personal:name": name.encode(),
                b"personal:age": age.encode(),
                b"academic:department": dept.encode(),
                b"academic:course": course.encode(),
                b"academic:marks": marks.encode()
            })

    connection.close()


def import_from_csv(file_path):
    connection, table = get_table()

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        with table.batch() as batch:
            for row in reader:
                batch.put(row["student_id"].encode(), {
                    b"personal:name": row["name"].encode(),
                    b"personal:age": row["age"].encode(),
                    b"academic:department": row["department"].encode(),
                    b"academic:course": row["course"].encode(),
                    b"academic:marks": row["marks"].encode()
                })

    connection.close()


def search_by_department(department):
    connection, table = get_table()
    results = []

    for key, data in table.scan():
        dept = data.get(b"academic:department", b"").decode()

        if dept.lower() == department.lower():
            student = {"student_id": key.decode()}

            for column, value in data.items():
                student[column.decode()] = value.decode()

            results.append(student)

    connection.close()
    return results