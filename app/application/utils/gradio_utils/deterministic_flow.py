def is_confirmation(msg: str) -> bool:
    """Check if the message is a confirmation."""
    confirmations = [
        "si", "sí", "ok", "confirmado", "afirmativo",
        "claro", "por supuesto", "de acuerdo",
        "correcto", "vale", "entendido", "seguro", "así es",
    ]
    return msg.strip().lower() in confirmations