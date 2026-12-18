"""Application entrypoint.

Generated from the approved architecture: one router per component that owns
endpoints, one route per endpoint the API spec declares. Every generated route
is a stub that returns a typed placeholder, so the service starts, serves its
OpenAPI document and passes its tests before a single handler is implemented.
"""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import inspect

from app import auth
from app.database import DATABASE_URL, engine
from app.seed import seed_from_env

_ALEMBIC_INI = Path(__file__).resolve().parent.parent / "alembic.ini"


def prepare_database() -> None:
    """Bring the database up to the migrations when the application starts.

    The schema comes from the Alembic migrations in alembic/versions/, never from
    `create_all`, which cannot change a table that already exists. A database that
    `create_all` built before there were migrations has tables but no migration record:
    the first migration describes what it built, so it is marked as applied and only the
    later ones run.
    """
    if not _ALEMBIC_INI.is_file():
        raise RuntimeError(
            "alembic.ini is missing beside app/, so the database cannot be prepared. "
            "Restore alembic.ini and alembic/ (the Dockerfile copies both into the image)."
        )
    from alembic import command
    from alembic.config import Config
    from alembic.script import ScriptDirectory

    config = Config(str(_ALEMBIC_INI))
    config.set_main_option("script_location", str(_ALEMBIC_INI.parent / "alembic"))
    config.set_main_option("sqlalchemy.url", DATABASE_URL.replace("%", "%%"))
    tables = set(inspect(engine).get_table_names())
    if tables and "alembic_version" not in tables:
        command.stamp(config, ScriptDirectory.from_config(config).get_base())
    command.upgrade(config, "head")


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Prepares the database and seeds the first users (app/seed.py) on startup and not at
    import, so importing the application never opens a connection. A test can therefore
    point `get_db` at a database of its own, and a deployment whose `DATABASE_URL` names a
    server that is not up fails where you can read the error, not while pytest collects.
    """
    prepare_database()
    seed_from_env()
    yield


app = FastAPI(
    title="kitchen inventory 2",
    description="Kitchen Inventory Management FULL-STACK APPLICATION / BUILD PROMPT Use the following prompt in an AI application development tool. Objective Build a simple, responsive full-stack Kitchen Inventory Management application for households and small kitchens. Help users track ingredients, monitor stock and expiry dates, reduce waste, and plan grocery purchases. Core features 1. Dashboard: Display total items, low-stock items, expiring soon, expired items and recent stock activity. 2. Inventory: Add, edit, search, filter and archive items. Capture item name, category, quantity, unit, minimum stock, storage location, purchase date, optional expiry date and cost. 3. Stock management: Record purchases, consumption, waste and adjustments. Maintain a transaction history and prevent negative stock. 4. Expiry tracking: Support separate batches with different expiry dates. Highlight expired items and items expiring within seven days; suggest using the earliest-expiring valid batch first. 5. Shopping list: Suggest items below their minimum stock level. Allow manual additions, quantity changes and marking items as purchased. Confirm stock updates to avoid duplicate entries. User interface Use a clean, minimal teal and neutral colour palette with light and dark modes. Provide navigation for Dashboard, Inventory, Stock Activity, Shopping List and Settings. Use compact tables on desktop and readable lists on mobile. Include clear empty, loading, error and success states. Technical requirements Use React with TypeScript for the frontend, Python FastAPI for the backend and PostgreSQL for persistent storage. Implement REST APIs, input validation, secure authentication and per-user data isolation. Store inventory items, batches, stock transactions and shopping list entries with appropriate relationships. Use database transactions for stock changes. Validation and acceptance criteria Users can add an ingredient, record purchases and consumption, and see accurate stock balances after",
    version="0.1.0",
    lifespan=lifespan,
)

# The SPA runs on a different origin than the API, so the browser refuses its calls
# unless that origin is allowed here. In development that is the Vite dev server; when
# deployed, the platform injects the frontend's real URL as ALLOWED_ORIGINS (comma
# separated). Point ALLOWED_ORIGINS at the real thing and nothing else has to change.
_dev_origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
_allowed_origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=_allowed_origins or _dev_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router)


@app.get("/health")
async def health() -> dict[str, str]:
    """Liveness probe, and the only route here that is not a stub."""
    return {"status": "ok"}
