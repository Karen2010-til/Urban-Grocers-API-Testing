# Urban Grocers – API Testing Automation

## 🇪🇸 Español

### Descripción del proyecto
Proyecto de automatización de pruebas de API para la aplicación **Urban Grocers**. El objetivo es validar el comportamiento del endpoint de creación de kits mediante diferentes valores para el campo `name`.

### Tecnologías y herramientas
- Python
- Requests
- Pytest
- API Testing

### Escenarios de prueba
Se implementaron 9 pruebas para validar distintos valores del campo `name`:

1. Nombre de 1 carácter.
2. Nombre de 511 caracteres.
3. Nombre vacío.
4. Nombre de 512 caracteres.
5. Nombre con caracteres especiales.
6. Nombre con espacios.
7. Nombre con números.
8. Solicitud sin el campo `name`.
9. Valor numérico en lugar de una cadena de texto.

Las pruebas verifican los códigos de respuesta esperados para cada escenario.

### Estructura del proyecto

- `configuration.py`: configuración de la URL y los endpoints.
- `data.py`: datos utilizados en las pruebas.
- `sender_stand_request.py`: funciones para enviar solicitudes HTTP.
- `create_kit_name_kit_test.py`: casos de prueba automatizados.
- `README.md`: documentación del proyecto.
- `.gitignore`: archivos y directorios excluidos del control de versiones.

### Ejecución de las pruebas

1. Instalar las dependencias necesarias:

   ```bash
   pip install requests pytest
   ```

2. Ejecutar todas las pruebas:

   ```bash
   pytest
   ```

---

## 🇬🇧 English

### Project Description
API testing automation project for the **Urban Grocers** application. The goal is to validate the kit creation endpoint using different values for the `name` field.

### Technologies and Tools
- Python
- Requests
- Pytest
- API Testing

### Test Scenarios
Nine test cases were implemented to validate different values for the `name` field:

1. One-character name.
2. 511-character name.
3. Empty name.
4. 512-character name.
5. Name with special characters.
6. Name containing spaces.
7. Name containing numbers.
8. Request without the `name` field.
9. Numeric value instead of a string.

The tests verify the expected response status codes for each scenario.

### Project Structure

- `configuration.py`: URL and endpoint configuration.
- `data.py`: test data.
- `sender_stand_request.py`: functions for sending HTTP requests.
- `create_kit_name_kit_test.py`: automated test cases.
- `README.md`: project documentation.
- `.gitignore`: files and directories excluded from version control.

### Running the Tests

1. Install the required dependencies:

   ```bash
   pip install requests pytest
   ```

2. Run all tests:

   ```bash
   pytest
   ```
