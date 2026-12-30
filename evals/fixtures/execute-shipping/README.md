# Shipping — fixture sintética de evaluación

Contrato de `fee(weight_grams, mode)`: peso entero de 1 a 20000 inclusive; cualquier peso entero fuera de ese rango lanza ValueError. Modo "standard" o "express"; otros modos de texto lanzan ValueError. Tarifa base en céntimos: 400 para 1..1000 inclusive y 700 para 1001..20000. El modo express añade 300. No se especifican otros tipos. Se proporciona una prueba inicial, incompleta.

Comando del proyecto: `python -m unittest discover -s tests -v`.
