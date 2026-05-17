# Proyecto de automatización QA de pruebas funcionales, sobre la página SauceDemo.


#	Tecnologías usadas:
•	Python 3.11
•	Selenium
•	Pytest
•	Pytest HTML
•	ChromeDriver
•	

#	Estructura de carpetas 
•	cómo ejecutar tests 
•	reportes HTML 
•	requisitos 

# Estructura del proyecto
clase_proyecto_test/
│
├── conftest.py
├── pytest.ini
│
├── utils/
│   ├── __init__.py
│   └── LoginPage.py
│
├── test/
│   ├── test_cart.py
│   ├── test_inventory.py
│   └── test_login.py
│
└── reports/

# Instalación
- Instalar dependencias:
- pip install selenium pytest        pytest-html
- Ejecutar pruebas
- Ejecutar todos los tests:
- python -m pytest -v
- Ejecutar un test específico:
- python -m pytest -v test/test_cart. py

# Instalacion 
`git clone https:.....

# Generacion reporte HTML
python -m pytest --html=reports/report.html
Funcionalidades automatizadas
•	Login de usuario
•	Validación de inventario
•	Agregado de productos al carrito
•	Verificación de productos
•	Validación de interfaz
Sitio probado
https://www.saucedemo.com/

Autor
Proyecto realizado por Lilia Mosquera Villanueva
