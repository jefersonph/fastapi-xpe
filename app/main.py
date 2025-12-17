from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import clientes, produtos, pedidos
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(clientes.router, prefix=f"{settings.API_V1_PREFIX}/clientes", tags=["clientes"])
app.include_router(produtos.router, prefix=f"{settings.API_V1_PREFIX}/produtos", tags=["produtos"])
app.include_router(pedidos.router, prefix=f"{settings.API_V1_PREFIX}/pedidos", tags=["pedidos"])


@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "FastAPI XPE API is running", "version": settings.APP_VERSION}


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
