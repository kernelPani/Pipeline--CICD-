# Usar una imagen base ligera de Python
FROM python:3.9-slim

# Establecer directorio de trabajo
WORKDIR /app

# Copiar archivos de requerimientos e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código fuente
COPY src/ src/

# Exponer el puerto
EXPOSE 5000

# Comando para correr la aplicación
CMD ["python", "src/app.py"]
