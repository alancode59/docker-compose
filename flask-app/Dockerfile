# Imagen base oficial de Python (versión 3.10)
FROM python:3.12

# Define el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de dependencias al contenedor
COPY requirements.txt .

# Instala las dependencias del proyecto
RUN pip install -r requirements.txt

# Copia todo el código del proyecto al contenedor
COPY . .

# Comando que se ejecuta al iniciar el contenedor
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000", "--reload"]