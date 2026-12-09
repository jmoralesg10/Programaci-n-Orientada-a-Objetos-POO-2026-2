# Actividad 6 — Interfaz Gráfica y Archivos de Texto (CRUD)

**Curso:** Programación Orientada a Objetos (2026-2S)  
**Institución:** Universidad Nacional de Colombia  
**Docente:** Walter Hugo Arboleda Mazo  
**Autor:** Jeysson Arturo Morales Gomez  

## Descripción
Aplicación de escritorio desarrollada en **Python** con **Tkinter** que implementa un formulario de agenda con persistencia en el archivo de texto plano `agenda_crud.txt` mediante las cuatro operaciones básicas **CRUD**:

- **Create:** Registra un nuevo contacto (nombre y teléfono) en `agenda_crud.txt`, validando campos vacíos y evitando duplicados por nombre.
- **Read:** Consulta y muestra en el visor los contactos almacenados en `agenda_crud.txt` (permitiendo filtrar por nombre).
- **Update:** Busca un contacto existente por nombre y actualiza su información en el archivo de texto.
- **Delete:** Elimina un contacto por nombre y reescribe el archivo con los registros restantes.

## Estructura del Proyecto
- `A6_CRUD_Contactos.py`: Contiene el modelo (`ItemAgenda`), la persistencia en archivo (`RepositorioTexto`) y la interfaz gráfica (`VistaCRUD`).
- `agenda_crud.txt`: Archivo de texto donde se almacenan los registros con el delimitador `;` (se crea automáticamente al ejecutar el programa si no existe).
