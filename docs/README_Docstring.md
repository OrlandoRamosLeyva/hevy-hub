# Guía Rápida de Documentación y Buenas Prácticas en Funciones

Esta guía te ayudará a escribir funciones profesionales, legibles y fáciles de mantener, siguiendo las mejores prácticas de Python.

---

## 📝 Estructura Básica de una Función

```python
def calculate_total(price: float, quantity: int, discount: float = 0) -> float:
    """
    Calcula el precio total después de aplicar un descuento.

    Args:
        price: Precio unitario del producto.
        quantity: Cantidad de unidades.
        discount: Porcentaje de descuento (0-100). Default es 0.

    Returns:
        El precio total después de aplicar el descuento.

    Raises:
        ValueError: Si el descuento está fuera del rango 0-100.

    Examples:
        >>> calculate_total(10, 2)
        20.0
        >>> calculate_total(100, 1, 10)
        90.0
    """
    if discount < 0 or discount > 100:
        raise ValueError("Discount must be between 0 and 100")

    total = price * quantity
    discount_amount = total * (discount / 100)
    return total - discount_amount
```

##  Cómo Verificar tu Documentación
# Ejecuta doctests para validar ejemplos en docstrings
```bash
    python -m doctest -v nombre_archivo.py
```

## 🎯 Resumen Final

| Elemento | Sintaxis / Formato |
| :--- | :--- |
| **Docstring** | `"""Descripción... Args... Returns... Raises... Examples..."""` |
| **Tipos de argumentos** | `def func(arg1: str, arg2: int) -> bool:` |
| **Tipos de retorno** | `-> List[Dict[str, Any]]` |
| **Valor por defecto** | `arg: str = "default"` |
| **Excepciones** | Documenta en `Raises` en el docstring |


