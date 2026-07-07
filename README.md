# Expense Tracker

Mini aplicación fullstack para registrar y consultar gastos personales.

## Stack

- **Backend:** Python 3.9, FastAPI, SQLAlchemy, SQLite
- **Frontend:** Angular 19, TypeScript
- **Tests:** pytest, httpx
- **Infraestructura:** Docker, docker-compose, GitHub Actions

---

## Arranque local

### Requisitos previos
- Python 3.9
- Node.js 20+

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

API disponible en `http://localhost:8000`  
Documentación interactiva en `http://localhost:8000/docs`

### Frontend

```bash
cd frontend/expense-tracker-frontend
npm install
npm start
```

Aplicación disponible en `http://localhost:4200`

---

## Arranque con Docker

```bash
docker-compose up --build
```

- Frontend: `http://localhost:4200`
- Backend: `http://localhost:8000`

---

## Tests

```bash
cd backend
pytest test_main.py -v
```

13 tests cubriendo: creación, listado, edición, eliminación, filtros por categoría y fecha, resumen y validaciones de entrada.

---

## Funcionalidades

**Mínimas (implementadas)**
- Registrar gasto con importe, categoría, descripción y fecha
- Listar todos los gastos
- Eliminar un gasto
- Resumen: total global y desglose por categoría

**Opcionales (implementadas)**
- Filtrar por categoría y/o rango de fechas
- Editar un gasto existente

---

## Decisiones técnicas

**FastAPI sobre Flask/Django:** generación automática de documentación OpenAPI y validación de datos con Pydantic integrada, lo que reduce código boilerplate y facilita el contrato con el frontend.

**SQLite:** suficiente para una aplicación de este alcance y elimina la necesidad de levantar un servidor de base de datos externo. Fácilmente sustituible por PostgreSQL cambiando la URL de conexión en `database.py`.

**SQLAlchemy ORM:** previene SQL injection por diseño al parametrizar todas las consultas. No se construye SQL con concatenación de strings en ningún punto.

**Pydantic en schemas:** toda la entrada de usuario pasa por validación estricta antes de llegar a la base de datos: el importe debe ser mayor que 0, los campos de texto no pueden estar vacíos.

**CORS restringido:** los orígenes permitidos se configuran mediante la variable de entorno `ALLOWED_ORIGINS` (por defecto `http://localhost:4200`), evitando exponer la API a cualquier origen.

**Orden de rutas en FastAPI:** `/expenses/summary` está definida antes de `/expenses/{expense_id}` para evitar que FastAPI interprete "summary" como un ID numérico.
