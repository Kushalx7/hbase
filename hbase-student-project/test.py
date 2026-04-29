import happybase

connection = happybase.Connection('localhost', port=9090)

print("Tables:", connection.tables())

connection.close()