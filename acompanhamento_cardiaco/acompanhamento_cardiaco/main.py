from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from acompanhamento_cardiaco.auth.auth_router import router as auth_router
from acompanhamento_cardiaco.database import Base, engine
from acompanhamento_cardiaco.measurements.measurement_router import (
    router as measurements_router,
)
from acompanhamento_cardiaco.reports.report_router import router as reports_router
from acompanhamento_cardiaco.users.user_router import router as users_router

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="API de Acompanhamento de Saúde Cardíaca",
    version="1.0.0",
    description=(
        "API REST para apoiar pacientes com problemas cardíacos "
        "no monitoramento da saúde."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        'http://localhost:4200',
        'http://127.0.0.1:4200',
        'http://localhost:8100',
        'http://127.0.0.1:8100',
        'http://localhost',
        'https://localhost',
        'capacitor://localhost',
        'ionic://localhost',
    ],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)


app.include_router(users_router, prefix="/v1")
app.include_router(measurements_router, prefix="/v1")
app.include_router(auth_router, prefix="/v1")
app.include_router(reports_router, prefix="/v1")
