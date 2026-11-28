# Marca la carpeta "crud" como paquete de Python.
# CRUD = Create, Read, Update, Delete. Aquí ponemos las funciones que
# hablan DIRECTAMENTE con la base de datos (usando la sesión de SQLAlchemy).
# Separar esta lógica de las rutas (endpoints) hace el código más testeable
# y reutilizable: la misma función se podría usar desde distintos endpoints.
