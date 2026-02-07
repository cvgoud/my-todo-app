FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
   """
   Read a text file and return a list of todos
   """
   with open(filepath, 'r') as file_local:
      todos_local = file_local.readlines()
      return todos_local


def write_todos(todos_arg,filepath=FILEPATH):
   """
   Write a list of todos into a text file
   """
   with open(filepath, 'w') as file_local:
      file_local.writelines(todos_arg)

print("I will be displayed whenever this current Python script, or any Python script which imports this current Python script runs.")
print(__name__)

if __name__ == "__main__":
   print("I will be displayed only if this current Python script runs.")
   print(__name__)

#One more thing to notice is the value of __name__ is different in both the above print statements.
