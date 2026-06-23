"""Módulo de tabelas fiscais estáticas offline: NCM, CFOP, CST, CEST, alíquotas ICMS."""

try:
    from ._tools import register
except ImportError:  # fastmcp ausente (SDK leve, sem extra [server])
    register = None  # type: ignore
from .schemas import (
    CESTResponse,
    CFOPResponse,
    CSTResponse,
    ICMSAliquotaResponse,
    NCMResponse,
)
from .tools import (
    consultar_aliquota_icms,
    consultar_cest,
    consultar_cfop,
    consultar_ncm,
    validar_cst_tool,
)

__all__ = [
    "CESTResponse",
    "CFOPResponse",
    "CSTResponse",
    "ICMSAliquotaResponse",
    "NCMResponse",
    "consultar_aliquota_icms",
    "consultar_cest",
    "consultar_cfop",
    "consultar_ncm",
    "register",
    "validar_cst_tool",
]
