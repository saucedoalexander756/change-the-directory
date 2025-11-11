import os

#get the directory of current work
directorio_actual = os.getcwd()

#Change directory
os.chdir("C:/Users/alexa/OneDrive/Escritorio/Personal estudios/automatizar")
print(f"Nuevo directorio: {os.getcwd()}")

#back
os.chdir("..") #one nivel top
