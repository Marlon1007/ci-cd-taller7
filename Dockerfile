# Imagen oficial ligera de Python
FROM python:3.12-alpine

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar la aplicación
COPY app.py .

# Eliminar archivos innecesarios para reducir el tamaño de la imagen
RUN rm -rf venv

# Puerto de Flask
EXPOSE 5000

# Ejecutar la aplicación
CMD ["python", "app.py"]
