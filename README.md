# Annie-s-Business

Como primer paso se deberá crear un entorno virtual con el comando:

```bash
python -m venv venv
```

Luego se deberá activar el entorno virtual con el comando:

```bash
source venv/Scripts/activate
```

Segundo paso: se deberá crear una carpeta dentro de /app/docs/ para guardar los archivos csv descomprimidos.

(descargar los archivos csv del siguiente enlace: https://www.pwc.com/us/en/careers/university-relations/data-and-analytics-case-studies-files.html)

Tercer paso: Para levantar el proyecto se deberá ejecutar el comando:

```bash
python run.py
```

Cuarto paso y último: se deberán ejecutar los siguientes comandos para crear los datos de prueba y reportes de Annie:

```bash
python create_db_data.py
```
```bash
python transform_sales_data.py
```