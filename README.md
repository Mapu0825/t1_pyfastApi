# 🎓 FastAPI + CLI

API REST para la **gestión de aprendices**, construida con **FastAPI** 🚀 y **MongoDB** 🍃, desplegada en **Render** ☁️, junto con una **interfaz de consola (CLI)** 💻 que consume la API.

🌐 **API en producción:** https://t1-pyfastapi-i8ht.onrender.com
📖 **Documentación interactiva (Swagger):** https://t1-pyfastapi-i8ht.onrender.com/docs

---

## 📋 Tabla de contenido

- [✨ Qué se ha hecho](#-qué-se-ha-hecho)
- [🛠️ Tecnologías](#️-tecnologías)
- [📁 Estructura del proyecto](#-estructura-del-proyecto)
- [⚙️ Instalación](#️-instalación)
- [🔐 Configuración de la base de datos](#-configuración-de-la-base-de-datos)
- [▶️ Ejecutar la API en local](#️-ejecutar-la-api-en-local)
- [💻 Usar el CLI](#-usar-el-cli)
- [🔗 Endpoints](#-endpoints)
- [🧾 Campos del aprendiz](#-campos-del-aprendiz)
- [☁️ Despliegue en Render](#️-despliegue-en-render)
- [🐞 Problemas encontrados y cómo se resolvieron](#-problemas-encontrados-y-cómo-se-resolvieron)
- [👩‍💻 Autora](#-autora)

---

## ✨ Qué se ha hecho

- ✅ API REST con **FastAPI** y operaciones **CRUD** completas sobre aprendices.
- ✅ Validación de datos con **Pydantic** (incluido el correo con `EmailStr`).
- ✅ Conexión a una base de datos **MongoDB Atlas** con **PyMongo**.
- ✅ Credenciales fuera del código: la URI de conexión se lee desde variables de entorno (`.env`).
- ✅ Respuestas `404` claras cuando el aprendiz no existe o el ID no es válido.
- ✅ Despliegue de la API en **Render** desde GitHub.
- ✅ Interfaz de consola (`views.py`) con menú interactivo para consumir la API con **requests**.
- ✅ Manejo de errores en el CLI: tiempo de espera agotado, falta de conexión y respuestas de error de la API.
- ✅ Documentación del proyecto en este README.

---

## 🛠️ Tecnologías

| Tecnología | Uso |
|------------|-----|
| 🐍 Python | Lenguaje principal |
| ⚡ FastAPI | Framework de la API |
| 🦄 Uvicorn | Servidor ASGI |
| 🧩 Pydantic + `email-validator` | Modelos y validación de datos |
| 🍃 PyMongo (`pymongo[srv]`) | Conexión con MongoDB Atlas |
| 🔑 python-dotenv | Lectura de variables de entorno desde `.env` |
| 🌍 Requests | Consumo de la API desde el CLI |
| ☁️ Render | Hosting de la API |

---

## 📁 Estructura del proyecto

```
.
├── src/
│   ├── main.py              # 🚪 Punto de entrada de la API (rutas)
│   ├── models/
│   │   ├── database.py      # 🍃 Conexión a MongoDB
│   │   └── model.py         # 🧩 Modelos Pydantic (TraineeModel, TraineeUpdateModel)
│   ├── templates/
│   │   └── controllers.py   # 🎮 Lógica de cada operación
│   └── views/
│       └── views.py         # 💻 Interfaz de consola (CLI)
├── test/
│   └── test_main.py         # 🧪 Pruebas
├── .env                     # 🔐 Variables de entorno (NO se sube a GitHub)
├── .env.example             # 📝 Plantilla del .env
├── requeriments.txt         # 📦 Dependencias
└── README.md                # 📖 Este archivo
```

---

## ⚙️ Instalación

1. 📥 Clona el repositorio:
   ```bash
   git clone https://github.com/Mapu0825/t1_pyfastApi.git
   cd t1_pyfastApi
   ```
2. 🧪 Crea y activa un entorno virtual:
   ```bash
   python -m venv venv
   # Windows (PowerShell)
   venv\Scripts\activate
   # Linux / macOS
   source venv/bin/activate
   ```
3. 📦 Instala las dependencias:
   ```bash
   pip install -r requeriments.txt
   ```

> ⚠️ En `requeriments.txt` **cada librería va en su propia línea**. Si dos quedan pegadas (por ejemplo `email-validatorfastapi`), `pip` falla con `No matching distribution found`.

---

## 🔐 Configuración de la base de datos

La API lee la cadena de conexión desde la variable de entorno `MONGO_URL`. **Nunca** escribas usuario y contraseña directamente en el código.

1. 📝 Copia la plantilla y renómbrala:
   ```bash
   # Windows (PowerShell)
   copy .env.example .env
   # Linux / macOS
   cp .env.example .env
   ```
2. ✏️ Abre `.env` y pon tu URI real de MongoDB Atlas:
   ```
   MONGO_URL=mongodb+srv://USUARIO:CONTRASENA@cluster0.xxxxx.mongodb.net/?appName=Cluster0
   ```
   - Sin comillas y sin `:` al final.
   - Si la contraseña tiene caracteres especiales (`@`, `:`, `/`), codifícalos en formato URL.
3. 🌐 En **MongoDB Atlas → Network Access**, permite la IP desde donde se conecta la API (tu equipo en local, o `0.0.0.0/0` para que funcione desde Render).
4. 🙈 Verifica que `.env` esté en el `.gitignore` para no subirlo a GitHub.

---

## ▶️ Ejecutar la API en local

```bash
uvicorn src.main:app --reload
```

La API quedará disponible en http://127.0.0.1:8000 y su documentación en http://127.0.0.1:8000/docs 🎉

Al arrancar verás en la terminal `Conexion exitosa a MongoDB` si la conexión funciona.

---

## 💻 Usar el CLI

```bash
python src/views/views.py
```

> ⏳ **Ojo:** la API está en el plan gratuito de Render. Si lleva un rato sin uso, la primera petición puede tardar hasta un minuto en responder mientras el servicio "despierta".

### 🧭 Menú

| Opción | Acción |
|--------|--------|
| 1️⃣ | 📋 Listar todos los aprendices |
| 2️⃣ | 🔍 Buscar aprendiz por ID |
| 3️⃣ | ➕ Crear aprendiz |
| 4️⃣ | ✏️ Actualizar aprendiz |
| 5️⃣ | 🗑️ Eliminar aprendiz |
| 0️⃣ | 👋 Salir |

---

## 🔗 Endpoints

**Base URL:** `https://t1-fastapi-jk1f.onrender.com`

| Método | Ruta | Descripción | Respuestas |
|--------|------|-------------|------------|
| 🟢 GET | `/` | Mensaje de bienvenida | `200` |
| 🟢 GET | `/trainees` | Obtener todos los aprendices | `200` |
| 🟢 GET | `/trainees/{id}` | Obtener un aprendiz por ID | `200`, `404` |
| 🟡 POST | `/trainees` | Registrar un nuevo aprendiz | `201`, `422` |
| 🔵 PUT | `/trainees/{id}` | Actualizar un aprendiz | `200`, `404`, `422` |
| 🔴 DELETE | `/trainees/{id}` | Eliminar un aprendiz | `200`, `404` |

> ℹ️ Las rutas se escriben **sin** `/` al final (`/trainees`, no `/trainees/`).
> `404` aparece cuando el aprendiz no existe o el ID no tiene un formato válido de MongoDB. En PUT también aparece si el cuerpo no trae ningún campo para actualizar.

---

## 🧾 Campos del aprendiz

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `document` | texto | 🪪 Documento de identidad |
| `firstname` | texto | 🙋 Nombres |
| `lasname` | texto | 🙋 Apellidos (el campo se llama así en la API) |
| `email` | email | 📧 Correo electrónico |
| `age` | entero | 🎂 Edad |
| `program` | texto | 📚 Programa de formación |
| `record_number` | entero | 🔢 Número de ficha |

En las respuestas, cada aprendiz incluye además `id`, que es el identificador generado por MongoDB. En el `PUT` todos los campos son opcionales y no se puede cambiar `document`.

Ejemplo de cuerpo para `POST /trainees`:

```json
{
  "document": "1234567890",
  "firstname": "Ana",
  "lasname": "Pérez",
  "email": "ana@correo.com",
  "age": 22,
  "program": "Análisis y Desarrollo de Software",
  "record_number": 2900001
}
```

---

## ☁️ Despliegue en Render

- 🔨 **Build Command:** `pip install -r requeriments.txt`
- 🚀 **Start Command:** `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
- 🔐 **Variables de entorno:** en **Environment** de Render agrega `MONGO_URL` con la cadena de conexión a MongoDB (no se sube a GitHub).
- 🌐 **MongoDB Atlas:** en **Network Access** debe estar permitida la IP de Render (`0.0.0.0/0`); si no, la API responde `500` por no poder conectarse.

---

## 🐞 Problemas encontrados y cómo se resolvieron

| # | Problema | Solución |
|---|----------|----------|
| 1 | ❌ `Could not open requirements file: No such file or directory` | 📄 El archivo de dependencias no estaba en la raíz o tenía otro nombre. Se creó y se subió al repo, y el Build Command se ajustó a su nombre. |
| 2 | ❌ `ImportError: email-validator is not installed` | 📧 `EmailStr` necesita `email-validator`. Se agregó al archivo de dependencias. |
| 3 | ❌ `No matching distribution found for email-validation` | ✍️ El nombre del paquete estaba mal escrito. El correcto es `email-validator`. |
| 4 | ❌ `404 Not Found` desde el CLI | 🔗 La ruta correcta es `/trainees` (plural), no `/trainee`. Se corrigió la URL base. |
| 5 | ❌ `500 Internal Server Error` en `GET /trainees/{id}` | 🐛 En el controlador se usaba `ObjectId(id)` (la función `id` de Python) en vez del parámetro `trainee_id`. Se corrigió y se validó el ID con `ObjectId.is_valid`. |
| 6 | ❌ `NameError: name '_id' is not defined` al crear un aprendiz | 🔑 La clave del filtro iba sin comillas. Se cambió `{_id: ...}` por `{"_id": ...}`. |
| 7 | ❌ `NameError` / `HTTPExeption` en PUT y DELETE | ✍️ Se corrigió el nombre `HTTPException`, la variable `trainee_updated` y se sacó el `return` del `if` para que devuelva el resultado correcto. |
| 8 | ❌ `No matching distribution found for email-validatorfastApi` | 📄 Dos líneas de `requeriments.txt` quedaron pegadas. Se dejó una librería por línea. |
| 9 | ❌ `500` en Render por no conectarse a MongoDB | 🌐 Se permitió la IP de Render en Atlas (**Network Access**) y se quitó el `:` sobrante al final de la URI. |
| 10 | ⚠️ Usuario y contraseña de MongoDB escritos en el código | 🔐 Se movieron a la variable de entorno `MONGO_URL` (`.env` en local, **Environment** en Render). Como la contraseña antigua quedó en el historial de git, se debe cambiar en Atlas. |

---

## 👩‍💻 Autora

**Maria Rivera**  — [@Mapu08](https://github.com/Mapu08)