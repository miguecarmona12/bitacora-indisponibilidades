from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Table, Boolean
from sqlalchemy.orm import relationship
from database import Base
import datetime

empresa_aplicacion = Table(
    'empresa_aplicacion', Base.metadata,
    Column('empresa_id', Integer, ForeignKey('empresas.id', ondelete="CASCADE"), primary_key=True),
    Column('aplicacion_id', Integer, ForeignKey('aplicaciones.id', ondelete="CASCADE"), primary_key=True)
)

class Empresa(Base):
    __tablename__ = "empresas"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), unique=True, index=True)
    
    incidentes = relationship("Incidente", back_populates="empresa")
    usuarios = relationship("Usuario", back_populates="empresa")
    aplicaciones = relationship("Aplicacion", secondary=empresa_aplicacion, back_populates="empresas")

class Aplicacion(Base):
    __tablename__ = "aplicaciones"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), unique=True, index=True)
    # empresa_id is deprecated and will be ignored/dropped
    empresa_id = Column(Integer, nullable=True) 
    
    empresas = relationship("Empresa", secondary=empresa_aplicacion, back_populates="aplicaciones")
    incidentes = relationship("Incidente", back_populates="aplicacion")

class Categoria(Base):
    __tablename__ = "categorias"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), unique=True, index=True)
    
    productos = relationship("Producto", back_populates="categoria")
    incidentes = relationship("Incidente", back_populates="categoria")

class Producto(Base):
    __tablename__ = "productos"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), unique=True, index=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=True) # Ligado a Categoria
    
    categoria = relationship("Categoria", back_populates="productos")
    incidentes = relationship("Incidente", back_populates="producto")

class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(200), nullable=False)
    rol = Column(String(20), nullable=False) # 'admin', 'tecnico', 'cliente'
    empresa_id = Column(Integer, ForeignKey("empresas.id"), nullable=True) # Ligado a empresa si es cliente/tecnico restrictivo
    must_change_password = Column(Boolean, default=True, nullable=False)
    
    empresa = relationship("Empresa", back_populates="usuarios")
    incidentes_registrados = relationship("Incidente", back_populates="usuario")

class Incidente(Base):
    __tablename__ = "incidentes"
    
    id = Column(Integer, primary_key=True, index=True)
    empresa_id = Column(Integer, ForeignKey("empresas.id"), nullable=True)
    aplicacion_id = Column(Integer, ForeignKey("aplicaciones.id"), nullable=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=True)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=True)
    
    fecha_inicio = Column(DateTime, default=datetime.datetime.now)
    fecha_fin = Column(DateTime, nullable=True)
    duracion_minutos = Column(Float, nullable=False) # Duración de la caída
    motivo = Column(Text, nullable=True) # Razón o comentario adicional de la caída
    solucion = Column(Text, nullable=True) # Solución o acciones frente a la novedad
    ticket = Column(String(100), nullable=True) # Ticket/Caso reportado
    mes_reporte = Column(String(20), index=True) # Ej: "Abril 2024"
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True) # Quien registró la falla
    tipo_afectacion = Column(String(50), nullable=True)
    origen_afectacion = Column(String(50), nullable=True)
    causa_raiz = Column(Text, nullable=True)
    accion_correctiva = Column(Text, nullable=True)
    estado = Column(String(20), default="abierto")
    glpi_sync_at = Column(DateTime, nullable=True) # Última vez que la acción correctiva se comentó en el ticket GLPI
    
    empresa = relationship("Empresa", back_populates="incidentes")
    aplicacion = relationship("Aplicacion", back_populates="incidentes")
    categoria = relationship("Categoria", back_populates="incidentes")
    producto = relationship("Producto", back_populates="incidentes")
    usuario = relationship("Usuario", back_populates="incidentes_registrados")

class TokenBlacklist(Base):
    __tablename__ = "token_blacklist"
    
    id = Column(Integer, primary_key=True, index=True)
    token = Column(String(500), unique=True, index=True, nullable=False)
    agregado_en = Column(DateTime, default=datetime.datetime.now)

class FeatureFlag(Base):
    __tablename__ = "feature_flags"
    id = Column(Integer, primary_key=True, index=True)
    flag = Column(String(100), unique=True, nullable=False)
    activo = Column(Boolean, default=False)

class Adjunto(Base):
    __tablename__ = "adjuntos"
    id = Column(Integer, primary_key=True, index=True)
    incidente_id = Column(Integer, ForeignKey("incidentes.id", ondelete="CASCADE"), nullable=False)
    filename = Column(String(255), nullable=False)
    filepath = Column(String(500), nullable=False)
    uploaded_at = Column(DateTime, default=datetime.datetime.now)
    incidente = relationship("Incidente", backref="adjuntos")

class PreferenciaNotificacion(Base):
    __tablename__ = "preferencias_notificacion"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    tipo = Column(String(50), nullable=False)
    activa = Column(Boolean, default=True)

class Notificacion(Base):
    __tablename__ = "notificaciones"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)
    tipo = Column(String(50), nullable=False)
    titulo = Column(String(255), nullable=False)
    mensaje = Column(Text, nullable=True)
    leida = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.now)
    usuario = relationship("Usuario")

class Configuracion(Base):
    __tablename__ = "configuracion"

    clave = Column(String(100), primary_key=True, index=True)
    valor = Column(Text, nullable=True)
    actualizado_en = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)
    actualizado_por = Column(Integer, ForeignKey("usuarios.id"), nullable=True)


class AIConfig(Base):
    """Configuración del proveedor de IA almacenada en base de datos.
    Solo debe existir una fila (singleton). La API key se guarda cifrada en texto
    pero queda fuera del código fuente y del .env una vez configurada desde la UI."""
    __tablename__ = "ai_config"
    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String(50), nullable=False, default="gemini")   # gemini | openai | openai-compatible
    model = Column(String(100), nullable=True)                         # nombre del modelo
    api_key = Column(Text, nullable=True)                              # clave de la API
    base_url = Column(Text, nullable=True)                             # URL base (solo para OpenAI-compatible)
    updated_at = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)
