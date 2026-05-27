# 🏥 Medical24 - Sistema de Gestión de Medicamentos

Proyecto desarrollado en Python para administrar medicamentos y laboratorios mediante almacenamiento de datos en archivos JSON.

## 📌 Descripción

Medical24 es una aplicación de consola que permite registrar medicamentos y laboratorios, almacenar información de manera persistente y visualizar los datos registrados.

El sistema fue desarrollado utilizando Python y estructuras de datos dinámicas, incorporando manejo de archivos JSON para simular una pequeña base de datos.

---

## ⚙️ Funcionalidades

✔ Registrar medicamentos
✔ Registrar laboratorios
✔ Actualizar automáticamente el stock existente
✔ Validar datos ingresados
✔ Mostrar información almacenada
✔ Persistencia de datos utilizando archivos JSON

---

## 🧠 Conceptos aplicados

Durante el desarrollo del proyecto se utilizaron:

* Funciones
* Manejo de archivos JSON
* Validación de datos
* Ciclos `while`
* Estructuras de datos (`listas` y `diccionarios`)
* Manejo de rutas y archivos con `os`
* Formateo de información

---

## 📂 Archivos utilizados

El sistema genera automáticamente los siguientes archivos:

| Archivo           | Función                           |
| ----------------- | --------------------------------- |
| medicamentos.json | Almacena medicamentos registrados |
| laboratorios.json | Almacena laboratorios registrados |

---

## 💾 Persistencia de datos

El proyecto utiliza archivos JSON para almacenar información de manera permanente.

Ejemplo de medicamento almacenado:

```json id="a8m1qz"
{
    "nombre": "Paracetamol",
    "tipo": "Analgésico",
    "cantidad": 50
}
```

---

## ▶️ Ejecución

Para ejecutar el programa:

```bash id="z6n2wp"
python medical24.py
```

---

## 🖥️ Menú principal

```text id="u9r7kf"
1. Agregar medicamento
2. Agregar laboratorio
3. Mostrar información
4. Salir
```

---

## 🔄 Funcionamiento del stock

Si un medicamento ya existe en el sistema, el programa actualiza automáticamente la cantidad disponible en lugar de duplicar registros.

---

## 🛠️ Tecnologías utilizadas

* Python 3
* JSON
* Visual Studio Code

---

## 👨‍💻 Autor

Proyecto desarrollado con fines educativos para práctica de programación y manejo de archivos en Python.
