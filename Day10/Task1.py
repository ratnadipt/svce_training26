# Test Login API
# Rules:
# 1. username cannot be empty.
# 2. password cannot be empty.
# 3. username must be admin.
# 4. password must be admin@123.

class EmptyUsernameError(Exception):
  pass

class EmptyPasswordError(Exception):
  pass

class InvalidCredentialsError(Exception):
  pass

def login(username, password):
  if not username:
    raise EmptyUsernameError("Username cannot be empty.")

  if not password:
    raise EmptyPasswordError("Password cannot be empty.")

  if username != "admin" or password != "admin@123":
    raise InvalidCredentialsError("Invalid credentials.")

  print("Login successful!")


  try:
    login("admin", "admin@123")
  except EmptyUsernameError as e:
    print(e)
  except EmptyPasswordError as e:
    print(e)
  except InvalidCredentialsError as e:
    print(e)
  finally:
    print("login test completed!")
# Test case design:
# TC001 | admin  | admin@123 | Login successful
# TC002 | empty | admin@123 | username cannot be empty.
# TC003 | admin | empty | password cannot be empty.
# TC004 | admin | admin2324| invalid credentials.
# TC005 | adnf | jrer | invalid credentials.